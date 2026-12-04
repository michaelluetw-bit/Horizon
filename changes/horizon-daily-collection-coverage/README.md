# Horizon daily collection coverage

The shared primary/watchdog GitHub workflow no longer calculates the lower
edge as execution time minus 24 hours. It pins the prior canonical Git ref
and resumes each source from its last successful UTC cutoff, with a
10-minute overlap for recent publication/clock skew. The upper cutoff is
captured once before collection and is exclusive. Checks at the orchestrator
boundary enforce the time window even if an adapter returns out-of-window
items. No cron, permissions, watchdog handoff, four-file publication contract,
auto-merge policy or deployment change is part of this change.

A successful empty request advances its cursor; a failed/partially failed
source group keeps its last successful cutoff. RSS has independent cursors
per enabled, uniquely named feed, so one forbidden feed cannot block the
others. A source with no checkpoint bootstraps at 48 hours, and a failed
first attempt retains that initial floor. URL and native-item-ID hashes of
previously **published** articles suppress repeats for 14 days. Existing
same-run duplicate and topic selection rules still apply. No retroactive
changes or reruns are implied.

The dated receipt is an HTML comment only in the canonical Chinese summary
(not in the public site render). A next run reads it only from an immutable
commit on the main ref with a complete four-file edition; an unmerged or
incomplete publication cannot move the persisted cutoff. The Actions step
summary and `HORIZON_COLLECTION_COVERAGE` log separately show source
windows, held cutoffs, failure/success state and cross-edition dedupe counts.
An API success is not proof that a capped feed/top-items API returned all
upstream history. A legacy issue has no checkpoint (tagged bootstrap), and
the earlier Dec 3 gap is not claimed repaired by a subsequent first run.

After authorized deployment, check the first natural run's source windows
and whether failed sources retain their last successes. A second natural
run with the new merged receipt is needed to validate continuation;
compare adjacent windows, cross-edition dedupe and canonical publishing
separately, without manually rerunning production or altering past issues.
