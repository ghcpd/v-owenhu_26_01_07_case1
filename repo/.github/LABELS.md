# Labels

Label system for categorizing issues and PRs.

## Type Labels

### bug
Code defects requiring fixes.

### defect  
Code defects requiring fixes (duplicate of `bug`).

*Note: We have both `bug` and `defect` labels. Analysis shows 45 issues use `bug` while 12 use `defect` for the same purpose.*

### enhancement
Improvements to existing functionality.

### feature
New functionality additions.

### feature-request
Requests for new functionality (overlaps with `feature` and `enhancement`).

*Note: Three different labels exist for new/improved functionality with no clear usage guidelines.*

### documentation
Documentation updates.

### docs
Documentation updates (duplicate of `documentation`).

*Note: 18 issues use `documentation`, 22 use `docs`.*

## Priority Labels

### priority: critical
Must be addressed immediately.

### priority: high
Important, schedule soon.

### priority: medium
Normal priority.

### priority: low
Nice to have.

### P0
Critical priority (new system).

### P1
High priority (new system).

### P2
Medium priority (new system).

### P3
Low priority (new system).

*Note: Both `priority:` and `P` prefix systems are currently active. Some issues have labels from both systems, causing confusion about actual priority.*

## Label History

### December 2025
- Proposal to consolidate duplicate labels raised by community
- Unclear who has authority to approve label changes
- Proposal status: pending

### November 2025
- New `P` prefix priority system introduced
- No migration plan from old `priority:` system
- Both systems now coexist

### October 2025
- Informal preference stated for `docs` over `documentation`
- `documentation` label not removed, both continue in use
