# Closed Issues

This document archives resolved issues for the Task Management API project.

## Closed Issues

### Issue #102: Security vulnerability in authentication
**Created:** 2025-11-15  
**Closed:** 2025-11-16  
**Status:** Closed  
**Priority:** Critical  
**Labels:** security, bug  
**Assigned to:** @mike_lead

**Description:**
JWT tokens not properly validated, allowing unauthorized access.

**Resolution:**
Fixed validation logic and deployed hotfix v1.2.1.

**Comments:**
- @sarah_dev: This was marked Critical but closed without security review?
- @mike_lead: We needed to ship fast, the formal review process takes 2 weeks
- @lisa_pm: SECURITY.md says all security issues require review before closing
- @mike_lead: That's the ideal process, but not realistic for urgent fixes
- @tom_backend: So when do we follow SECURITY.md rules and when don't we?

---

### Issue #103: Inconsistent date formats in API responses
**Created:** 2025-11-20  
**Closed:** 2025-12-05  
**Status:** Closed  
**Priority:** Medium  
**Labels:** bug, api-consistency  
**Assigned to:** @tom_backend

**Description:**
Some endpoints return ISO 8601 dates, others return Unix timestamps.

**Resolution:**
Standardized all date responses to ISO 8601 format.

**Comments:**
- @john_qa: Should this have been in the v1.3 milestone or v1.4?
- @lisa_pm: The roadmap said "API consistency" is v1.4, but we shipped it in v1.3
- @sarah_dev: I thought v1.3 was feature-freeze for stability?
- @mike_lead: Roadmap is a guideline, not a hard rule. We ship when ready.
- @tom_backend: This makes planning future work really difficult

---

### Issue #104: Add project archival feature
**Created:** 2025-11-25  
**Closed:** 2025-12-10  
**Status:** Closed  
**Labels:** feature  
**Assigned to:** @sarah_dev

**Description:**
Need ability to archive projects instead of hard deletion.

**Resolution:**
Added `archived` status to projects and filter to exclude archived projects from default listing.

**Comments:**
- @tom_backend: PR was merged without two approvals - I thought that was required?
- @mike_lead: It was holding up the release, I approved and merged it
- @lisa_pm: CONTRIBUTING.md says "all PRs require 2 reviewers" - no exceptions listed
- @mike_lead: That's for external contributors. Internal team has flexibility.
- @sarah_dev: This implicit rule isn't written anywhere - how are new team members supposed to know?

