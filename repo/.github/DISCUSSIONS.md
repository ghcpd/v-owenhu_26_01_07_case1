# Discussions

Community discussions about the Task Management API project.

## Active Discussions

### Discussion #11: Label naming convention proposal
**Started:** 2025-12-10  
**Category:** Governance  
**Participants:** 12

**Topic:**
Proposal to standardize label naming conventions to reduce confusion.

**Key Points:**
- Current label system has duplicates (bug/defect, enhancement/feature)
- Proposal: consolidate to single labels per category
- Question: who has authority to approve this change?

**Thread:**
- @contributor_alex: Can we standardize on bug/enhancement/docs as the core labels?
- @mike_lead: Maintainers will decide on label changes
- @contributor_alex: But the governance doc says changes affecting contributors need an RFC process
- @lisa_pm: Labeling is a maintainer responsibility per GOVERNANCE.md section 3
- @sarah_dev: Section 3 says "technical decisions" - are labels technical or process?
- @mike_lead: We'll handle it, don't overthink this
- @contributor_bob: This ambiguity makes it hard to know what requires community input vs maintainer decision

**Status:** Open - unclear decision-making process

---

### Discussion #12: Breaking changes policy
**Started:** 2025-12-15  
**Category:** Development Process  
**Participants:** 8

**Topic:**
Should we adopt a formal breaking changes policy?

**Thread:**
- @contributor_carol: V1.3 had breaking changes without major version bump - is this intentional?
- @tom_backend: We generally follow semver but not strictly
- @contributor_carol: That makes it hard to know when it's safe to upgrade
- @mike_lead: We try to avoid breaking changes in minor versions, but sometimes necessary
- @sarah_dev: What's the criteria for "sometimes necessary"?
- @lisa_pm: It's case-by-case based on impact and urgency
- @contributor_carol: Could we document the decision framework?
- @mike_lead: Adding rigid rules will slow us down. We value flexibility.
- @john_qa: But flexibility without guidelines creates unpredictability for users

**Status:** No consensus on policy
