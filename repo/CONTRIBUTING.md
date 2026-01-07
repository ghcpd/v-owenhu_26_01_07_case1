# Contributing to Task Management API

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a feature branch
4. Make your changes
5. Submit a pull request

## Code Review Process

### Pull Request Requirements

All pull requests must meet the following requirements:

- **2 approvals required** from maintainers before merging
- All CI checks must pass
- Code must follow project style guidelines
- Tests must be included for new features
- Documentation must be updated if applicable
- QA sign-off required for changes affecting user-facing features

### Review Timeline

We aim to review pull requests within 5 business days. Please be patient as maintainers are volunteers.

## Issue Guidelines

### Creating Issues

When creating an issue, please:

1. Use the issue templates provided
2. Search existing issues to avoid duplicates
3. Provide clear reproduction steps for bugs
4. Include relevant system information

### Issue Labels

Use the following labels to categorize issues:

#### Type Labels
- **bug**: Something isn't working as intended
- **enhancement**: Improvements to existing functionality
- **documentation**: Documentation updates or clarifications

#### Priority Labels
- **priority: critical**: Requires immediate attention, blocks major functionality
- **priority: high**: Important, should be addressed soon
- **priority: medium**: Normal priority
- **priority: low**: Nice to have, low impact

### Label Usage Policy

- Use **bug** for defects in existing functionality
- Use **enhancement** for improvements or new features
- Documentation changes should use the **documentation** label
- Only maintainers can assign priority labels

## Milestones

Issues are organized into milestones corresponding to release versions. Maintainers will assign issues to appropriate milestones based on:

- Feature roadmap alignment
- Issue severity and priority
- Resource availability
- Release timeline

## Security Issues

**IMPORTANT**: Security vulnerabilities require special handling.

### Security Review Process

All security-related issues and pull requests must:

1. Be marked with the `security` label
2. Undergo security review by designated security reviewers
3. Be approved by security team before merging or closing
4. Follow responsible disclosure practices

Do not publicly disclose security vulnerabilities. Report them privately to security@example.com.

## Breaking Changes

We follow semantic versioning (semver):

- **Major version**: Breaking changes
- **Minor version**: New features, backward compatible  
- **Patch version**: Bug fixes, backward compatible

Breaking changes should only be introduced in major version releases.

*Note: In practice, the severity and adoption impact of breaking changes are evaluated case-by-case to determine the appropriate version bump.*

## Decision Making

### Maintainer Authority

Project maintainers have authority over:

- Technical architecture decisions
- Code quality standards
- Release timing and content
- Security issue handling

### Community Input

For changes affecting contributors or users:

- Open a discussion in GitHub Discussions
- Allow at least 1 week for community feedback
- Document the decision and rationale

However, maintainers retain final decision-making authority and may proceed with changes when timing requires faster action.

### Governance

Detailed governance structure can be found in GOVERNANCE.md (when available).

For urgent matters, maintainers may need to make quick decisions without full community consultation.

## Roadmap Alignment

Contributors should review the project roadmap before starting major work:

- Check milestone descriptions for planned features
- Align contributions with roadmap priorities
- Discuss significant deviations with maintainers

The roadmap provides strategic direction for the project and helps coordinate community efforts.

## Quality Standards

### Code Quality

- Follow Python PEP 8 style guidelines
- Write clear, self-documenting code
- Include docstrings for all public functions
- Maintain test coverage above 80%

### Testing

- Unit tests required for all new code
- Integration tests for API endpoints
- Test both success and error cases

### Documentation

- Update README.md for user-facing changes
- Update API documentation for endpoint changes
- Include inline code comments for complex logic

## Communication

### Channels

- **GitHub Issues**: Bug reports and feature requests
- **GitHub Discussions**: Questions, ideas, and community discussion
- **Pull Requests**: Code review and technical discussion

### Response Expectations

- Issues: Maintainers will respond within 1 week
- Pull Requests: Initial review within 5 business days
- Security Issues: Response within 24 hours

## Questions?

If you have questions about contributing:

1. Check existing documentation
2. Search GitHub Discussions
3. Open a new discussion thread
4. Tag maintainers if urgent

Thank you for contributing to Task Management API!
