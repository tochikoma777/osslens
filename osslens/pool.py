"""候选池：append-only 观测序列、去重、分通道打分、观察期判定。

★ 两个通道分别排序，分数不可跨通道比较（设计方案 §6.1）。
★ 分数只用于排序，绝不用于升档（§6.2 / 红线 #12）——本模块不返回任何档位。
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from typing import Any

from .collect import RepoSnapshot
from .config import Config, Layout
from .util import (
    Clock,
    append_jsonl,
    as_int,
    as_str,
    days_between,
    fmt_iso,
    parse_iso,
    r4,
    read_jsonl,
    start_of_day,
    start_of_week,
    zscore,
)

OBSERVATION_KIND = "observation"
HOT = "hot"
CLASSIC = "classic"
WATCHLIST = "watchlist"
CHANNELS = (HOT, CLASSIC, WATCHLIST)

# 路径 B / A1：自动链选候选时的跳过事件（与 depth.EVENT_BLOCKED / EVENT_DOWNGRADE 同值；
# 沿用 cli._record_blocked / build_ledger_event 里已有的字面写法，不额外引入 pool→depth 依赖）。
_AUTO_SKIP_EVENTS = frozenset({"blocked", "downgrade"})


@dataclass(frozen=True)
class Observation:
    repo: str
    channel: str
    observed_at: datetime
    snapshot_date: str
    stars: int
    forks: int
    created_at: str
    sha256: str
    degraded: tuple[str, ...]
    flags: tuple[str, ...] = ()

    def to_json(self) -> dict[str, Any]:
        return {
            "kind": OBSERVATION_KIND,
            "repo": self.repo,
            "channel": self.channel,
            "observed_at": fmt_iso(self.observed_at),
            "snapshot_date": self.snapshot_date,
            "stars": self.stars,
            "forks": self.forks,
            "created_at": self.created_at,
            "sha256": self.sha256,
            "degraded": list(self.degraded),
            "flags": list(self.flags),
        }

    @classmethod
    def from_json(cls, value: dict[str, Any]) -> Observation:
        return cls(
            repo=as_str(value.get("repo")),
            channel=as_str(value.get("channel"), CLASSIC),
            observed_at=parse_iso(as_str(value.get("observed_at"), "1970-01-01T00:00:00Z")),
            snapshot_date=as_str(value.get("snapshot_date")),
            stars=as_int(value.get("stars")),
            forks=as_int(value.get("forks")),
            created_at=as_str(value.get("created_at")),
            sha256=as_str(value.get("sha256")),
            degraded=tuple(sorted(as_str(item) for item in value.get("degraded", []) if item)),
            flags=tuple(sorted(as_str(item) for item in value.get("flags", []) if item)),
        )


@dataclass(frozen=True)
class RepoSeries:
    repo: str
    channel: str
    observations: tuple[Observation, ...]

    @property
    def latest(self) -> Observation:
        return self.observations[-1]

    @property
    def first_observed_at(self) -> datetime:
        return self.observations[0].observed_at

    @property
    def observed_days(self) -> int:
        return len(self.observations)


@dataclass(frozen=True)
class ScoreRow:
    repo: str
    channel: str
    score: float
    observations: int
    metrics: dict[str, float]


@dataclass(frozen=True)
class EligibilityRow:
    repo: str
    channel: str
    eligible: bool
    reason: str
    score: float


@dataclass(frozen=True)
class DiscoveryBudget:
    """新增仓库周预算（可累积）的状态快照。"""

    enabled: bool
    weekly_quota: int
    start_date: str
    weeks: int
    credits: int
    used: int
    available: int

    def to_json(self) -> dict[str, Any]:
        return {
            "enabled": self.enabled,
            "weekly_quota": self.weekly_quota,
            "start_date": self.start_date,
            "weeks": self.weeks,
            "credits": self.credits,
            "used": self.used,
            "available": self.available,
        }


def discovery_budget(
    config: Config, *, as_of: datetime, series: Sequence[RepoSeries] | None = None
) -> DiscoveryBudget:
    """按 UTC 自然周计算新增仓库预算：每周发放 quota 个，未用可累积。

    - 预算起算日为 `quota_start_date`（UTC 日期）；之前的旧仓库不追缴；
    - 已用 = 起算日至 as_of 之间首次观测的新增仓库数（区分大小写，按 repo 去重）；
    - `weekly_new_repo_quota <= 0` 或未配置起算日 = 不限制（向后兼容）。
    """
    discovery = config.pool.discovery
    quota = discovery.weekly_new_repo_quota
    start_text = discovery.quota_start_date.strip()
    if quota <= 0 or not start_text:
        return DiscoveryBudget(False, quota, start_text, 0, 0, 0, 0)
    start_day = datetime.strptime(start_text, "%Y-%m-%d").replace(tzinfo=UTC)
    as_of_utc = as_of.astimezone(UTC)
    if as_of_utc < start_day:
        weeks = 0
        credits = 0
    else:
        delta = (start_of_week(as_of_utc).date() - start_of_week(start_day).date()).days
        weeks = delta // 7 + 1
        credits = weeks * quota
    rows = load_series(config.layout) if series is None else series
    used = len(
        {
            item.repo
            for item in rows
            if start_day.date() <= item.first_observed_at.date() <= as_of_utc.date()
        }
    )
    return DiscoveryBudget(True, quota, start_text, weeks, credits, used, max(0, credits - used))


def observe(
    layout: Layout,
    snapshot: RepoSnapshot,
    *,
    channel: str,
    clock: Clock,
    flags: tuple[str, ...] = (),
) -> Observation:
    """追加一条观测——**永远追加，永不覆盖**（红线 #6）。"""
    repo_meta = snapshot.data.get("repo", {})
    observation = Observation(
        repo=snapshot.slug,
        channel=channel,
        observed_at=clock.now(),
        snapshot_date=snapshot.as_of[:10],
        stars=as_int(repo_meta.get("stars")),
        forks=as_int(repo_meta.get("forks")),
        created_at=as_str(repo_meta.get("created_at")),
        sha256=snapshot.sha256,
        degraded=snapshot.degraded_sources,
        flags=flags,
    )
    append_jsonl(layout.pool_jsonl, observation.to_json())
    return observation


def observe_targets(config: Config) -> tuple[str, ...]:
    """每日观测目标：watchlist ∪ 池内仓库 − pool.skip（确定性排序）。

    抽成函数供 pool.yml 调用，避免 workflow 里再写一遍过滤逻辑、也便于单测。
    """
    slugs = {*config.watchlist, *(item.repo for item in load_series(config.layout))}
    return tuple(sorted(slug for slug in slugs if not config.pool.skipped(slug)))


def load_series(layout: Layout) -> list[RepoSeries]:
    """把 append-only 事件流折叠成 (repo, channel) 序列；去重在此完成。

    去重语义：同一 repo 重复入池**不新增条目**，只让序列变长。
    """
    grouped: dict[tuple[str, str], list[Observation]] = {}
    for record in read_jsonl(layout.pool_jsonl):
        if as_str(record.get("kind")) != OBSERVATION_KIND:
            continue
        observation = Observation.from_json(record)
        if not observation.repo:
            continue
        grouped.setdefault((observation.repo, observation.channel), []).append(observation)
    series = [
        RepoSeries(
            repo=repo,
            channel=channel,
            observations=tuple(sorted(items, key=lambda item: (item.observed_at, item.sha256))),
        )
        for (repo, channel), items in grouped.items()
    ]
    return sorted(series, key=lambda item: (item.channel, item.repo))


def score_channel(
    config: Config, series: list[RepoSeries], *, channel: str, as_of: datetime
) -> list[ScoreRow]:
    rows = [item for item in series if item.channel == channel]
    if not rows:
        return []

    raw: list[dict[str, float]] = []
    for item in rows:
        if channel == HOT:
            raw.append(
                {
                    "star_delta_7d": float(_delta(item, as_of, field="stars")),
                    "stars": float(item.latest.stars),
                    "fork_delta_7d": float(_delta(item, as_of, field="forks")),
                }
            )
        else:
            raw.append(
                {
                    "stars": float(item.latest.stars),
                    "observations": float(len(item.observations)),
                }
            )

    weights = config.score.hot if channel == HOT else config.score.classic
    keys = sorted(weights)
    z_columns = {key: zscore([row[key] for row in raw]) for key in keys}
    scored: list[ScoreRow] = []
    for index, item in enumerate(rows):
        score = sum(weights[key] * z_columns[key][index] for key in keys)
        scored.append(
            ScoreRow(
                repo=item.repo,
                channel=channel,
                score=r4(score),
                observations=len(item.observations),
                metrics={key: r4(raw[index][key]) for key in keys},
            )
        )
    return sorted(scored, key=lambda row: (-row.score, row.repo))


def evaluate_eligibility(
    config: Config, series: list[RepoSeries], *, as_of: datetime
) -> list[EligibilityRow]:
    scores: dict[tuple[str, str], float] = {}
    for channel in sorted({item.channel for item in series}):
        for row in score_channel(config, series, channel=channel, as_of=as_of):
            scores[(row.channel, row.repo)] = row.score

    rows: list[EligibilityRow] = []
    for item in series:
        score = scores.get((item.channel, item.repo), 0.0)
        if item.channel == HOT:
            delta = _delta(item, as_of, field="stars")
            observed = days_between(as_of, item.first_observed_at)
            # 观察期先判：未满观察期的增量不可信，先让它跑几天（§6.3）
            if observed < config.pool.hot_observe_days:
                remain = config.pool.hot_observe_days - observed
                rows.append(
                    EligibilityRow(
                        item.repo,
                        item.channel,
                        False,
                        f"观察期未满：已观测 {observed} 天，还差 {remain} 天",
                        score,
                    )
                )
            elif delta < config.pool.hot_min_star_delta_7d:
                rows.append(
                    EligibilityRow(
                        item.repo,
                        item.channel,
                        False,
                        f"7 日 star 增量 {delta} < 门槛 {config.pool.hot_min_star_delta_7d}",
                        score,
                    )
                )
            else:
                rows.append(
                    EligibilityRow(
                        item.repo,
                        item.channel,
                        True,
                        f"7 日 star 增量 {delta} ≥ 门槛，观察期已满 {observed} 天",
                        score,
                    )
                )
        elif item.channel == CLASSIC:
            stars = item.latest.stars
            age = (
                days_between(as_of, parse_iso(item.latest.created_at))
                if item.latest.created_at
                else -1
            )
            if stars < config.pool.classic_min_stars:
                rows.append(
                    EligibilityRow(
                        item.repo,
                        item.channel,
                        False,
                        f"star {stars} < 门槛 {config.pool.classic_min_stars}",
                        score,
                    )
                )
            elif age < config.pool.classic_min_age_days:
                rows.append(
                    EligibilityRow(
                        item.repo,
                        item.channel,
                        False,
                        f"仓库年龄 {age} 天 < 门槛 {config.pool.classic_min_age_days} 天",
                        score,
                    )
                )
            else:
                rows.append(
                    EligibilityRow(
                        item.repo, item.channel, True, f"star {stars} ≥ 门槛，年龄 {age} 天", score
                    )
                )
        else:
            rows.append(
                EligibilityRow(
                    item.repo, item.channel, True, "watchlist 为意图层：直接进入深挖候选", score
                )
            )
    return sorted(rows, key=lambda row: (row.channel, not row.eligible, -row.score, row.repo))


def _delta(item: RepoSeries, as_of: datetime, *, field: str) -> int:
    """末次 − 7 日窗口起点；窗口内观测 <2 次返回 0（§6.1：不估算、不外推）。"""
    window_start = start_of_day(as_of) - timedelta(days=7)
    window = [obs for obs in item.observations if window_start <= obs.observed_at <= as_of]
    if len(window) < 2:
        return 0
    return int(getattr(window[-1], field) - getattr(window[0], field))


def threshold_flags(
    config: Config,
    series: list[RepoSeries],
    *,
    repo: str,
    channel: str,
    stars: int,
    created_at: str,
    observed_at: datetime,
) -> tuple[str, ...]:
    """D6-6：不达门槛**仍入池**，只在观测上打标并显示原因。

    watchlist 是意图层，不是入口过滤器（设计方案 §6.4）→ 直接豁免。
    """
    if channel == WATCHLIST:
        return ()
    flags: list[str] = []
    if channel == CLASSIC:
        if stars < config.pool.classic_min_stars:
            flags.append(f"below_classic_min_stars（{stars} < {config.pool.classic_min_stars}）")
        if created_at:
            age = days_between(observed_at, parse_iso(created_at))
            if age < config.pool.classic_min_age_days:
                flags.append(
                    f"below_classic_min_age_days（{age} < {config.pool.classic_min_age_days}）"
                )
        else:
            flags.append("unknown_classic_age（创建时间未获得）")
        return tuple(flags)

    history = [item for item in series if item.repo == repo and item.channel == HOT]
    previous = history[0].latest.stars if history else None
    if previous is None:
        flags.append("hot_delta_unknown（首次观测，增量需 ≥2 次）")
    else:
        delta = stars - previous
        if delta < config.pool.hot_min_star_delta_7d:
            flags.append(
                f"below_hot_min_star_delta_7d（{delta} < {config.pool.hot_min_star_delta_7d}）"
            )
    first = history[0].first_observed_at if history else observed_at
    observed = days_between(observed_at, first)
    if observed < config.pool.hot_observe_days:
        flags.append(f"below_hot_observe_days（{observed} < {config.pool.hot_observe_days} 天）")
    return tuple(flags)


def first_auto_slug(
    rows: Sequence[EligibilityRow],
    *,
    layout: Layout,
) -> str | None:
    """路径 B / A1：从 `pool eligible` 既有打分排序里取首个可深挖候选（每 run 只取 1 个）。

    ★ 只读真源、不写任何文件：不新增 select 命令、不写 chosen.jsonl、不改
      `pool eligible` 只打印的语义（Q4）；这是自动 analyze 段内部的入参决定，
      不把 ①–⑧ 串成编排器（Q-K1-2）。分数只用于排序、绝不升档（红线 #12）。
    ★ 跳过（本轮不再选）：已产出报告 / 已 blocked / 已降级双写留痕的 slug（红线 #10）。
    ★ 无候选返回 None → 调用方按 pool.yml `[skip] 无候选仓库` 语义退出码 0、不产生任何调用。
    """
    spent: set[str] = set()
    for record in read_jsonl(layout.costs_jsonl):
        if as_str(record.get("event")) in _AUTO_SKIP_EVENTS:
            repo = as_str(record.get("repo"))
            if repo:
                spent.add(repo)

    for row in rows:
        if not row.eligible or row.repo in spent:
            continue
        owner, _, repo = row.repo.partition("/")
        # 已产出报告：reports/<owner>__<repo>__<date>.md（确定性 regenerate 产物）
        if owner and repo and any(layout.reports_dir.glob(f"{owner}__{repo}__*.md")):
            continue
        return row.repo
    return None
