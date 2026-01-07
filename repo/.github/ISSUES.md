# Issues

This document tracks all open issues in the Task Management API project.

## Open Issues

### Issue #1: API returns 500 error when task title is empty
**Created:** 2025-12-15  
**Status:** Open  
**Priority:** High  
**Labels:** bug, api  
**Assigned to:** @sarah_dev

**Description:**
When creating a task with an empty title, the API should return a 400 Bad Request, but instead returns 500 Internal Server Error.

**Steps to reproduce:**
1. POST to /api/tasks with `{"title": ""}`
2. Observe 500 error

**Expected:** 400 error with validation message  
**Actual:** 500 Internal Server Error

**Comments:**
- @mike_lead: This should be marked as `critical` not just `high` - it affects API stability
- @sarah_dev: I labeled it as `bug` but some team members say it should be `enhancement` since we're improving error handling
- @john_qa: Confused about priority - roadmap says all 500 errors are P0, but this is marked P1?

---

### Issue #3: Project endpoint returns deleted projects
**Created:** 2025-12-20  
**Status:** Open  
**Priority:** Critical  
**Labels:** bug, data-integrity  
**Assigned to:** @sarah_dev

**Description:**
GET /api/projects returns projects that were soft-deleted. This exposes sensitive data from archived projects.

**Impact:** High - data privacy concern

**Comments:**
- @john_qa: This should be in the v2.0 milestone according to the roadmap
- @mike_lead: No, v2.0 is for new features only. This is a bug fix for v1.5
- @lisa_pm: But the roadmap document says "data integrity improvements" are v2.0 scope
- @tom_backend: I'm confused - do I target v1.5 or v2.0 branch for this fix?
- @mike_lead: Just fix it in main, we'll sort out milestones later

