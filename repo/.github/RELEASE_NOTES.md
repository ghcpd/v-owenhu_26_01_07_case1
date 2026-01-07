# Release Notes

## v1.4.0 - December 1, 2025

### Features
- Task priority filtering
- Project search improvements
- Bulk operations support

### Bug Fixes
- Fixed task status transitions
- Corrected date validation logic
- Improved error messages

### Breaking Changes
- Response format for error messages changed from string to object
- All API responses now include standardized error structure

### Discussion Thread

**Thread 1: Undocumented Breaking Change**
- @contributor_alex: My client code broke - response format changed but docs said "backward compatible"
- @tom_backend: Breaking change only affects error responses, not success responses
- @contributor_alex: Release notes say "all API responses now include..." - that's not just errors
- @mike_lead: Technically backward compatible if you handle errors properly
- @contributor_bob: This needed a major version bump per semver
- @mike_lead: We generally follow semver but not strictly - it's more art than science

**Thread 2: Semver Policy Unclear**
- @contributor_carol: Can we document when breaking changes require major vs minor bump?
- @lisa_pm: Each case is evaluated based on impact and adoption
- @contributor_carol: What's the criteria for evaluation?
- @mike_lead: We consider user impact, migration complexity, and release timing
- @john_qa: Would help to have this written down for predictability

---

## v1.3.0 - November 15, 2025

### Features
- Project archival (Issue #104)
- Task template system
- Enhanced filtering

### Bug Fixes
- Date format standardization
- Performance improvements
- Security patches

---

## v1.2.1 - November 16, 2025

### Security Fixes
- JWT validation vulnerability patched (Issue #102)

### Discussion Thread

**Emergency Process Questions**
- @sarah_dev: This patch was deployed without security review?
- @mike_lead: Emergency situation - couldn't wait for standard process
- @tom_backend: SECURITY.md doesn't mention emergency exceptions
- @mike_lead: Common sense judgment call given the severity
- @contributor_alex: How do we know what qualifies as "emergency"?
