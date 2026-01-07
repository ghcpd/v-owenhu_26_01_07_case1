# Pull Requests

This document tracks pull requests for the Task Management API project.

## Open Pull Requests

### PR #45: Implement bulk operations for tasks
**Opened:** 2025-12-28  
**Author:** @tom_backend  
**Status:** Open (Awaiting Review)  
**Target Branch:** main  
**Labels:** enhancement  
**Related Issue:** #2

**Description:**
Adds endpoints for bulk create, update, and delete operations for tasks.

**Changes:**
- Added POST /api/tasks/bulk
- Added PUT /api/tasks/bulk
- Added DELETE /api/tasks/bulk
- Updated validation utilities

**Review Comments:**
- @sarah_dev: Code looks good but we need 2 approvals per CONTRIBUTING.md
- @mike_lead: Actually, for PRs over 500 lines we require 3 reviewers
- @tom_backend: Wait, where is that documented? CONTRIBUTING.md says 2 reviewers for all PRs
- @mike_lead: It was discussed in team meeting last month - became policy but not written down yet
- @lisa_pm: How are external contributors supposed to know these unwritten rules?

**Review Status:**
- Approved by: @sarah_dev
- Requested changes from: None
- Awaiting: 1 more approval (or 2 more based on conflicting guidance)

---

## Merged Pull Requests (Recent)

### PR #41: Security patch for JWT validation
**Opened:** 2025-12-22  
**Merged:** 2025-12-22  
**Author:** @mike_lead  
**Status:** Merged  
**Target Branch:** main  
**Labels:** security, hotfix  
**Related Issue:** #102

**Description:**
Emergency security patch to fix JWT validation vulnerability.

**Changes:**
- Fixed token validation logic
- Added additional security checks

**Review Comments:**
- @sarah_dev: This was merged with zero reviews?
- @mike_lead: It's a critical security issue, couldn't wait for reviews
- @tom_backend: SECURITY.md says security patches need review before deployment
- @mike_lead: Emergency situations require judgment calls
- @lisa_pm: Where are emergency exceptions documented?

**Review Status:**
- Approved by: None (self-merged)
- Merged by: @mike_lead (author)
