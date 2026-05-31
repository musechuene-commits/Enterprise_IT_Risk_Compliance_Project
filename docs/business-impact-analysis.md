# Business Impact Analysis (BIA)

## Purpose

The purpose of this Business Impact Analysis (BIA) is to identify critical business functions, assess the potential impact of operational disruptions, and support business continuity and disaster recovery planning.

This assessment helps the organisation prioritize recovery efforts and reduce operational, financial, reputational, and compliance risks during major incidents.

---

# Scope

This assessment covers critical systems and services including:

- Microsoft 365 services
- Azure Entra ID
- Email systems
- Endpoint devices
- Shared drives
- Helpdesk operations
- Cloud services
- Remote access services
- Customer data systems

---

# BIA Objectives

The organisation aims to:

- Identify critical business functions
- Assess operational impact during disruptions
- Determine acceptable downtime thresholds
- Support disaster recovery planning
- Improve operational resilience
- Reduce cybersecurity and business risks

---

# Impact Categories

The following impact areas were considered during the assessment:

| Impact Area | Description |
|---|---|
| Operational Impact | Disruption to daily business operations |
| Financial Impact | Revenue loss or financial penalties |
| Reputational Impact | Damage to company reputation |
| Legal/Compliance Impact | Regulatory or legal consequences |
| Security Impact | Data compromise or unauthorized access |

---

# Critical Business Functions Assessment

| Business Function | System/Service | Impact if Unavailable | Recovery Priority | Maximum Acceptable Downtime |
|---|---|---|---|---|
| User Authentication | Azure Entra ID | Users unable to access systems | Critical | 2 Hours |
| Email Communication | Microsoft 365 | Loss of internal and external communication | High | 4 Hours |
| Helpdesk Operations | Ticketing Platform | Delayed incident response and support | High | 8 Hours |
| File Sharing and Collaboration | Shared Drives / Cloud Storage | Reduced productivity and collaboration | Medium | 12 Hours |
| Endpoint Operations | Employee Devices | Operational disruption for employees | Medium | 24 Hours |
| Customer Data Access | Internal Business Systems | Business and compliance impact | Critical | 2 Hours |
| Remote Access Services | VPN / Remote Access | Remote employees unable to work | High | 6 Hours |
| Security Monitoring | Security Tools / SIEM | Reduced threat visibility and detection | Critical | 2 Hours |

---

# Recovery Time Objectives (RTO)

| System/Service | Target Recovery Time |
|---|---|
| Azure Entra ID | 2 Hours |
| Microsoft 365 | 4 Hours |
| Shared Drives | 12 Hours |
| Ticketing Platform | 8 Hours |
| VPN Services | 6 Hours |
| Security Monitoring Systems | 2 Hours |

---

# Recovery Point Objectives (RPO)

| System/Service | Maximum Acceptable Data Loss |
|---|---|
| Customer Data Systems | 1 Hour |
| Shared File Storage | 4 Hours |
| Email Systems | 2 Hours |
| Ticketing Platform | 4 Hours |

---

# Key Risks Identified

The following risks may significantly impact business operations:

- Ransomware attacks
- Phishing attacks
- Cloud service outages
- Unauthorized access
- Data leakage incidents
- Endpoint compromise
- Backup failures
- Internet connectivity disruptions

---

# Business Continuity Strategies

The organisation may implement the following continuity measures:

- Regular data backups
- Cloud-based collaboration platforms
- Remote work capabilities
- Security monitoring and alerting
- Incident response procedures
- Access control and MFA
- Redundant communication channels

---

# Disaster Recovery Considerations

Recovery planning should include:

- Backup restoration testing
- Recovery procedures documentation
- Incident escalation procedures
- System recovery prioritization
- Alternative communication methods
- Recovery responsibilities and ownership

---

# Recommendations

The organisation should:

- Conduct regular BIA reviews
- Test backup restoration processes
- Improve incident response readiness
- Enhance security awareness training
- Implement stronger access controls
- Maintain updated disaster recovery procedures

---

# Review Cycle

This Business Impact Analysis should be reviewed annually or following major operational or infrastructure changes.

---

# Approval

Approved by: Security Governance Team

Review Date: May 2027