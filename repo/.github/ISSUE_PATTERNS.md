# Issue Patterns Analysis

Analysis of recurring patterns in issue management.

## Identified Patterns

### Pattern: Internal vs External Contributor Treatment

**Description:**
Internal team members appear to follow different processes than external contributors, but these differences aren't documented.

**Examples:**
- External PR #47 waited 10 days with 3 reviews before merge
- Internal PR #41 merged same day with 0 reviews (security emergency)
- Issue #104: "Internal team has flexibility" on review requirements

**Impact:**
- Creates perception of insider/outsider divide
- External contributors confused about actual requirements
- Inconsistent enforcement of stated policies

**Discussion:**
Multiple contributors have asked for clarification on when documented rules apply vs when "judgment calls" override them. Maintainers cite context-dependency, but criteria remain undefined.

**Community Feedback:**
- @contributor_alex: "How do external contributors know which rules are flexible?"
- @contributor_bob: "This feels like there's a secret rulebook for the core team"
- @contributor_carol: "I followed CONTRIBUTING.md exactly but was told things work differently in practice"
