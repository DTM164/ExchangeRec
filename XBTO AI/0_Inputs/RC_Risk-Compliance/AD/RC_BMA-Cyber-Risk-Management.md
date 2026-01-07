PUBLIC PUBLIC   
![][image1]

BERMUDA MONETARY AUTHORITY  

Digital Asset Business Operational Cyber Risk Management  Code of Practice 

JANUARY 2024

1   
PUBLIC 

Table of Contents 

I. LEGISLATIVE BASIS AND SCOPE OF CODE .............................................................................. 4 II. INTRODUCTION............................................................................................................................. 4 III. PROPORTIONALITY PRINCIPLE.................................................................................................. 4 IV. SECTION I \- IDENTIFICATION OF ASSETS AND RISKS ............................................................ 5 

4.1 Board Level Governance of Cyber Risk...................................................................................... 5 4.2 The Role of the Chief Information Security Officer (CISO)........................................................ 5 4.3 The Operational Cyber Risk Management Programme................................................................ 5 4.4 Three Lines of Defense Model (3LOD)...................................................................................... 6 4.5 Risk Assessment Process............................................................................................................ 6 4.6 The Re-evaluation of Controls.................................................................................................... 6 4.7 Information Technology (IT) Audit Plan .................................................................................... 6 4.8 Cyber Insurance ......................................................................................................................... 7 4.9 Assets Identification................................................................................................................... 7 4.10 Managing Outsourcing and Third-Party Service Provider Cyber Risk ......................................... 7 4.11 Cloud Computing....................................................................................................................... 7 4.12 End-User Developed Systems (End User Computing)................................................................. 8 4.13 Staff Vetting Process.................................................................................................................. 8 4.14 The Security Review of New Projects and IT Systems................................................................ 8 

V. SECTION II – DETECT AND PROTECT CONTROLS.................................................................... 8 5.1 IT Service Management ............................................................................................................. 8 5.2 Performance and Capacity Management..................................................................................... 8 5.3 Threat Intelligence and Vulnerability Alerting............................................................................ 9 5.4 IT Incident Management ............................................................................................................ 9 5.5 IT Security Incident Management............................................................................................... 9 5.6 Notification of Cyber Reporting Events to the Authority............................................................. 9 5.7 Multi-factor Authentication...................................................................................................... 10 5.8 Logical Access Management.................................................................................................... 10 5.9 Awareness and Training........................................................................................................... 11 5.10 Data Classification and Security............................................................................................... 11 5.11 Data Loss Prevention (DLP)..................................................................................................... 11 5.12 Data Protection and Governance............................................................................................... 11 5.13 Mobile Computing ................................................................................................................... 11 5.14 Protection against Malicious Code............................................................................................ 11

2 

PUBLIC   
PUBLIC 

5.15 Securing Nonpublic Data.......................................................................................................... 11 5.16 Data Availability Management................................................................................................. 12 5.17 Penetration Testing and Vulnerability Assessments.................................................................. 12 5.18 Patch Management................................................................................................................... 12 5.19 Data Deletion/Sanitisation Policy ............................................................................................. 12 5.20 Network Security Management ................................................................................................ 12 5.21 Denial of Service Defence (DOS Defence)............................................................................... 12 5.22 Secure Application Development ............................................................................................. 13 5.23 Smart Contracts........................................................................................................................ 13 5.24 DLT/Blockchain Security......................................................................................................... 13 5.25 Logging and Monitoring........................................................................................................... 14 5.26 Use of Cryptography................................................................................................................ 14 5.27 Physical Security Requirements of Storage Facilities................................................................ 14 

VI. SECTION III – RESPONSE AND RECOVERY CONTROLS ........................................................ 14 6.1 Business Continuity and Disaster Recovery Planning ............................................................... 14 VII. IMPLEMENTATION...................................................................................................................... 14 VIII.GLOSSARY.................................................................................................................................... 15

3 

PUBLIC   
PUBLIC PUBLIC   
**I. LEGISLATIVE BASIS AND SCOPE OF CODE** 

This document outlines the Bermuda Monetary Authority’s (Authority or BMA) Digital Assets  Business (DAB) Operational Cyber Risk Management Code of Practice (Code). This Code applies to  all DABs. 

The Authority is issuing the Code pursuant to the powers under Section 6 of the Digital Asset Business  Act 2018\. The Code establishes duties, requirements, standards and procedures to be complied with in relation to operational cyber risk management. The Code should be read in conjunction with: 

• Section 6 of the Digital Asset Business Act 2018 

• Digital Asset Business (Cyber Risk) Rules 2023 

• Digital Asset Business Code of Practice 2023   
• Digital Asset Business Custody Code of Practice 2024 

**II. INTRODUCTION** 

Cyber incidents can cause significant financial losses and/or reputational impact to DABs and their  clients. The confidentiality, integrity and availability of information, in all its forms, is critical to the  daily operations of DABs. 

The Code is designed to promote the stable and secure management of information technology systems  of regulated entities. It is deliberately not exhaustive. DABs must implement their own technology risk  programmes, determine what their top risks are and decide the appropriate risk response. DABs must be  able to provide evidence that there is adequate board visibility and governance of cyber risk. 

Failure to comply with provisions set out in the Code will be a factor taken into account by the Authority  in determining whether a registrant is meeting its obligation to conduct its business in a sound and prudent  manner. 

For the specific purpose of reading this Code, DABs should have regard to the following: 

1\. ***Must** \-*Denotesthat the standard is mandatory; the DAB must implement either what is prescribed  in the Code, or a comparable or higher standard that registrants can demonstrate yields similar  protection levels (concerning its business model); 

2\. ***Should** \-* While not mandatory, denotes a strong recommendation from the Authority; a registrant  may depart from it where it has documented a valid reason; 

3\. ***May \-*** Denotes that the standard is optional; and   
***Best practice** \-* Includes recognised standards such as those adopted by the National Institute of  Standards and Technology or the International Organisation for Standardization. 

**III. PROPORTIONALITY PRINCIPLE** 

The Authority appreciates that DABs have varying risk profiles arising from the nature, scale, and  complexity as well as the inherent risk profile of the business and that those DABs with higher risk  profiles would require more comprehensive governance and risk management frameworks to conduct business in a sound and prudent manner. 

Accordingly, the Authority will assess the DAB’s compliance with the Code in a proportionate manner 4   
PUBLIC PUBLIC   
relative to its inherent risk (i.e., nature, scale, complexity and risk profile). These elements will be considered collectively rather than individually (e.g., a DAB could be relatively small in scale but carry out extremely complex business and, therefore, would still be required to maintain a sophisticated risk management framework). In defining these elements: 

1\. ***Nature*** **\-** Includes the relationship between clients and the DAB or characteristics of the service  provided (e.g., a DAB that maintains custody of clients’ assets versus one that outsources the  custody). To provide another example, an open blockchain infrastructure and a private blockchain  infrastructure are different, with different inherent risks; 

2\. ***Scale*** **\-** Includes size aspects such as volume of the business conducted or the size of the balance sheet in conjunction with materiality considerations (e.g., an assessment of the  impact of a DAB’s failure); and 

3\. ***Complexity** \-* Includes items such as organisational structures and product design. 

In assessing the existence of sound and prudent business conduct, the Authority will have regard for both  its prudential objectives and the appropriateness of each Code provision for the DAB, taking into account  that DAB’s nature, scale, complexity and risk profile. 

The proportionality principle discussed above applies to all sections of the Code, regardless of whether the principle is explicitly mentioned. 

**IV. SECTION I \- IDENTIFICATION OF ASSETS AND RISKS** 

**4.1 Board Level Governance of Cyber Risk** 

The board of directors (board) and senior management team must have oversight of cyber risks. The  board must approve a cyber risk policy document at least on an annual basis. The cyber risk may be  covered in a standalone cyber risk policy document or expressly set forth as a section in a broader risk  policy document (e.g., the operational risk policy). Regular updates detailing the overall cyber risk status  must be available to the board and senior management. 

**4.2 The Role of the Chief Information Security Officer (CISO)** 

The role of CISO must be allocated to the appropriately qualified member of staff or the outsourced resource. It should be noted, however, that ifthe role is outsourced, oversight responsibility remains with the board. 

The role of the CISO is to deliver the operational cyber risk management programme. The CISO role is  expected to be of sufficient seniority to facilitate the delivery of the operational cyber risk management  programme. 

**4.3 The Operational Cyber Risk Management Programme** 

The objectives of the cyber risk policy must be delivered by an operational cyber risk management  programme. This must include: 

1\. A risk assessment process to identify, evaluate and manage cyber risks; 

2\. Data governance, classificationcontrols and information security controls; and 3\. Detection, protection, response and recovery controls.

5   
PUBLIC PUBLIC   
The programme should define, document and communicate policies, processes and procedures that direct  the management of cyber risk. The DAB must employ adequate cyber risk personnel to manage its cyber  security risks. The DAB must require personnel (and provide opportunity and resources) to remain  current in changing cybersecurity threats and countermeasures. 

Further, the cybersecurity programme should outline policies surrounding how the DAB will tackle  market abuse and, where applicable, under what conditions it will halt trading, suspend or close offending  client accounts and notify relevant authorities. 

**4.4 Three Lines of Defense Model (3LOD)** 

The Authority requires that cyber risk governance should follow a 3LOD model, namely: operational  management, risk management and audit. 

**4.5 Risk Assessment Process**  

The operational cyber risk management programme must include a risk assessment process which comprises: 

1\. ***Identification \-*** The organisation understands the cyber risk to operations, assets and individuals; 2\. ***Measurement*** \- The organisation understands the potential impact and consequences of these risks; 3\. ***Response \-*** For each type of risk identified, a risk response must be decided; the risk response  

should be consistent with the criticality of the asset, and the level of risk tolerance; and 4\. ***Monitoring and reporting \-*** A risk register should be maintained to monitor risks. 

The registrant’s risk assessments must be documented and retained for at least five years in a manner  that allows the reports to be provided to the Authority upon request. 

**4.6 The Re-evaluation of Controls** 

The control environment should be continuously monitored and evaluated to: 

1\. Identify control deficiencies and initiate improvement actions; 

2\. Plan, organise and maintain standards for internal control assessment and assurance activities;  and 

3\. Evaluate whether the control environment is compliant with laws, regulations and contractual  requirements. 

**4.7 Information Technology (IT) Audit Plan** 

The third line of defence, audit, should provide the audit committee of the board (or equivalent) an  independent and objective assessment of the effectiveness of controls as required. An annual IT audit plan must be developed and approved by the audit committee of the board or its equivalent. Audits may be carried out by a qualified internal audit resource or by qualified third-parties.

6   
PUBLIC PUBLIC   
**4.8 Cyber Insurance** 

DABsshould consider the benefits of purchasing a cyber insurance policy, which may be used to mitigate  financial loss from a cyber incident. DABs should review the adequacy of their cyber insurance coverage  at least on an annual basis. 

**4.9 Assets Identification** 

An asset inventory must be put in place, detailing all information assets. The information must be  classified in terms of its value, legal requirements, sensitivity and criticality to the organisation. 

1\. All information assets must be owned by a designated part of the business; 2\. Information owners are responsible for classifying information and information assets; 3\. Classifications and associated protective controls for information should take account of business    
needs for sharing or restricting information and the business impacts associated with such needs;  and 

4\. An appropriate set of procedures for information labelling and handling should be developed and  implemented. 

**4.10 Managing Outsourcing and Third-Party Service Provider Cyber Risk** 

Where the DAB outsources cyber-related functions either externally to third parties or internally to other  affiliated entities, the registrant must ensure oversight and clear accountability for all outsourced  functions as if these functions were performed internally and subject to the registrant’s own standards of governance and internal controls. 

The registrant must also ensure the service agreement includes terms on compliance with jurisdictional laws and regulations, cooperation with the Authority and access to data and records in a timely manner. The senior management team must understand the risks associated with IT outsourcing. It is important  to note an organisation can never outsource responsibility for governance and risk. 

Contractual terms and conditions must contain provisions governing the roles, relationships, obligations  and responsibilities of all contracting parties. 

A risk assessment must be completed before any third-party blockchain applications, smart contracts,  platforms or services are used in any systems environment (i.e., development, test, production). DABs  must ensure they are fully aware of risks associated with third-party IT suppliers. 

**4.11 Cloud Computing** 

The use of cloud computing services must be risk-assessed. The risk profile of cloud computing must be  assessed according to the type of cloud architecture, (i.e., public cloud, private cloud, community cloud and hybrid cloud). A cloud risk assessment must include an analysis of security architecture and operations, as well as the following topics: 

1\. ***Governance and Enterprise Risk Management (ERM) \-*** The ability of an organisation to govern  and measure enterprise risk introduced by cloud computing, the ability to assess the risk of a  cloud provider adequately, and the definition of roles and responsibilities; 

2\. ***Legal issues*** **\-** Potential legal issues include protection requirements for information and  computer systems, security breach disclosure laws, regulatory requirements, privacy 

7   
PUBLIC PUBLIC   
requirements and international laws or regulations;   
3\. ***Compliance and audit \-*** Maintaining and proving compliance when using cloud computing;  evaluating how cloud computing affects compliance with internal security policies, as well as  compliance requirements (regulatory and legislative); and 

4\. ***Information governance*** \- Governing data that is placed in the cloud (i.e., the identification and  control of data in the cloud), compensating controls that can be used to deal with the loss of physical control when moving data to the cloud. 

As part of the cloud risk assessment, a review of roles and responsibilities must be completed to define  which party is responsible for operating and monitoring each cyber risk control. 

**4.12 End-User Developed Systems (End User Computing)** 

The risk from any end user-developed systems should be assessed, given that end users may develop systems that do not follow formal IT standards. This may increase the risk of security incidents relating  to data security or availability outages. 

**4.13 Staff Vetting Process** 

The screening of staff is an important control used to minimise personnel risks. Therefore, DABs must  implement a staff vetting process. 

**4.14 The Security Review of New Projects and IT Systems** 

New projects that involve data or systems classified as critical must be subject to a technology risk  assessment to identify and respond to any potential new risks introduced. Minor changes should be  security reviewed as part of the standard change process. 

**V. SECTION II – DETECT AND PROTECT CONTROLS** 

**5.1 IT Service Management** 

IT service management processes should be in place to assist in the management of stable and secure IT  systems, services and operations and should include: 

• Configuration management 

• Change management 

• Software release management 

• Incident and problem management 

**5.2 Performance and Capacity Management** 

A capacity and performance management process must be in place to ensure that services achieve agreed  and expected performance, satisfying current and future demand. The following tasks must be undertaken  as a minimum: 

• Service performance and capacity analysis 

• Research and monitoring of the current service performance

8   
PUBLIC PUBLIC   
• Capacity and performance modelling 

• Service performance and capacity planning 

• Demand forecasting and resource planning 

**5.3 Threat Intelligence and Vulnerability Alerting** 

DABs should consider using threat intelligence and vulnerability alerting servicesto provide information  about new cyber threats and vulnerabilities. This information can then be used to assist with threat  response protective measures. 

**5.4 IT Incident Management** 

An IT incident occurs when there is an unexpected disruption to the standard delivery of IT services. An  incident management process must be in place to restore normal IT service following the incident and ensure minimal impact on business operations. 

**5.5 IT Security Incident Management** 

A formal IT security incident response process must be established. Consideration should be given to  creating a Computer Security Incident Response Team (CSIRT). All employees, contractors and third party users must be made aware of the procedure for reporting incidents. 

A post-incident review must take place; this review should establish the root cause of the incident and  conclude any remedial action required. 

The IT incident management procedure should also define when a major incident becomes a crisis. Roles  and responsibilities should be defined. Management of communications to internal and external  stakeholders should also be clearly defined. 

Scenario-based or “tabletop” response exercises should be held to prepare for any real incidents that may  occur and test the processes in place. DABs should consider contracting with an external organisation  that specialises in security incident investigation and response so that their services are available in the  event of a major security incident. 

**5.6 Notification of Cyber Reporting Events to the Authority** 

DABs must have documented policies and procedures to address actions taken, client notifications and notifications to the Authority applicable to an event or suspicion of hack, theft, compromise or attack. This includes any situation whereby a digital asset being kept in custody  has been compromised (or cyber reporting event as defined in the Act). Procedures must be reviewed and audited annually and include velocity limit, freeze and circuit breaker actions  

designed to protect assets in an emergency. 

As per the Act, a cyber reporting event is defined as “Any act that results in unauthorised access to,  disruption or misuse of the electronic systems or information stored on such systems of a licensed  undertaking, including any breach of security leading to the loss or unlawful destruction or unauthorised  disclosure of or access to such systems or information”, where : 

(a) a cyber reporting event has the likelihood of adversely impacting clients;

9   
PUBLIC PUBLIC   
(b) a DAB has reached a view that there is a likelihood that loss of its system availability will have an  adverse impact on its business; 

(c) a DAB has reached a view that there is a likelihood that the integrity of its information or data has  been compromised and may have an adverse impact on its business; 

(d) a DAB has become aware that there is a likelihood that there has been unauthorised access to its  information systems whereby such would have an adverse impact on its business; 

(e) a DAB has become aware that there is a likelihood that a digital asset being kept in custody has been  compromised; or 

(f) an event has occurred for which a notice is required to be provided to a regulatory body or  government agency. 

When in doubt about whether an event is reportable, DABsshould consult with the Authority for guidance. A senior representative must notify the Authority within 24 hours from the time that there is either a  determination or a confirmation of an event (whichever is sooner). 

Following the initial notification, DABs are expected to keep the Authority regularly updated on progress  throughout the remediation of the incident. An incident report containing details of the incident, the root cause, actions taken to minimise impact and any actual adverse impact to the organisation must be  prepared. This must be submitted within 14 days of the initial incident notification date. If the root cause  has not been confirmed, then the report must still be submitted detailing information known to date. The  Authority may then request further updates, but this will be determined on a case-by-case basis. 

DABs are expected to maintain logs of all cybersecurity incidents together with a timeline of events and  details of actions taken to resolve them. Incident investigation and response logs (note this does not  include actual system event logs) must be available for inspection upon the Authority’s request at any  time and kept for a minimum of five years. 

**5.7 Multi-factor Authentication** 

For any web-based services provided by a DAB where user authentication is required, multi factor authentication must be used. 

**5.8 Logical Access Management** 

Procedures must be in place to manage the allocation of access rights to information systems and services. Employees, third parties and customers using IT systems must be authorised to do so through an approved  process to ensure the access and level of privilege is appropriate to their role. 

Roles and areas of responsibility should be segregated as much as possible to minimise opportunities for  misuse, abuse of privileges and unauthorised or unintentional modification. Access to systems and data should only be granted to individuals confirmed as having a requirement.  

An audit log of all access changes must be maintained to demonstrate proof of proper access rights management. Specific processes and audit trails should exist to manage the access and  transactions performed by super users or system administrators. Audit logs must be stored so 

10   
PUBLIC PUBLIC   
that they are available for review by the Authority for at least five years. 

**5.9 Awareness and Training** 

Cyber risk awareness training must be completed by all staff at least annually. Staff responsible for cyber risk and cybersecurity should also have the relevant skills and training to carry out their role. 

**5.10 Data Classification and Security** 

Information must be classified and protected in a manner commensurate with its sensitivity, value and  criticality. All sensitive details and content should be removed or anonymised if personal or otherwise  sensitive information is used for testing purposes. 

**5.11 Data Loss Prevention (DLP)** 

DABs must have DLP controls in place for their primary business applications. Therefore, DABs must  perform an assessment of their (DLP) control requirements. Typically, this assessment references the  level of data classification, potential unauthorised data egress points and appropriate mitigating controls. 

**5.12 Data Protection and Governance** 

DABs must perform an assessment of their compliance against applicable data protection requirements. Where Personally Identifiable Information (PII) is processed, this must be in accordance with data  protection/privacy laws relevant to each jurisdiction of operation.  

Data governance controls should be documented to define how data assets are formally managed  throughout the enterprise. These should include data quality, handling, security and retention. Storage  limitation should also be defined, along with setting limits as to how long data is to be stored (i.e., to  prevent unnecessary storage). 

**5.13 Mobile Computing** 

Mobile computing services, including “bring your own device” scenarios, must be subject to a risk  assessment and secured with appropriate controls. 

**5.14 Protection against Malicious Code** 

Controls to detect and block malicious code (or suitable mitigating controls) must be deployed at both  the endpoint (i.e., desktop and mobile devices), as well as the network level. Malicious code includes  computer viruses, ransomware, spyware, network worms, Trojan horses and backdoors. 

**5.15 Securing Nonpublic Data** 

Data classified as nonpublicmust be protected by an appropriate level of security. The Authority requires that nonpublic data (including PII) be protected by encryption at rest and when transmitted over public networks. Where encryption is not feasible, mitigating controls may be used, by exception.

11   
PUBLIC PUBLIC   
**5.16 Data Availability Management** 

DABs should put in place a data integrity and availability strategy commensurate with the requirements  of the business service. The strategy may include one or more backups, replication, database logs and  image snapshots. Periodic testing of the strategy should be performed. 

**5.17 Penetration Testing and Vulnerability Assessments** 

DABs must assess their risk and determine a suitable security testing programme. The following should  be considered as a minimum baseline: 

1\. Regular penetration testing of internet-facing services by an independent and qualified testing company (minimum annual frequency); 

2\. A security assessment for any new internet-facing services or changes to existing services to determine if they need to be penetration tested before they go live; 

3\. Internal vulnerability scanning (minimum six-month frequency); 

4\. External vulnerability scanning (minimum monthly frequency); and   
5\. Baseline standards to document secure configuration baselines of all network devices. **5.18 Patch Management** 

DABs must have patch management procedures that define the identification, categorisation and  prioritisation of security patches. Security patches must be tested and installed within a reasonable time  frame. DABs must pay close attention to a vendor’s end-of-support date as patches may no longer be  available after this date. 

**5.19 Data Deletion/Sanitisation Policy** 

The process for data deletion, sanitisation and disposal of all media types that are used by the business  should be documented and communicated to the appropriate staff. The media disposal and sanitisation  process should be tested periodically. 

**5.20 Network Security Management** 

Network segregation must be used effectively to create zones of enhanced security within a network. Any service accessing the internet must first be routed through an enhanced security zone.  

Network security tools should be used to detect network intrusions and provide alerts when an intrusion  occurs. Examples of a network intrusion detection tool include a network intrusion detection system/intrusion protection system. 

**5.21 Denial of Service (DOS) Defence**  

DABs must ensure they have conducted a risk assessment of DOS attacks and then deploy the appropriate  defences. The review should assess the following: 

• Inherent risk from a DOS attack to business services 

• Detection controls (how quickly an attack could be detected) 

• Mitigation controls (how effectively traffic can be dropped/cleaned)

12   
PUBLIC PUBLIC   
**5.22 Secure Application Development** 

Where application development takes place, a Secure Software Development Lifecycle must be in place  to embed secure development practices. Decentralised applications (Dapps) must be subject to a formal secure software development life cycle. This should formalise the following activities: 

1\. Design, build, test, deploy, monitor; 

2\. Secure application development in line with best-practice standards (e.g., the Open Web); and 3\. Open Web Application Security Project (OWASP) and the Decentralised Application Security Project (DASP). 

Best practices must include: 

1\. The testing of application modules using source code review, exception testing and compliance review to identify insecure coding practices and system vulnerabilities; 

2\. The use of separate environments for unit, integration and user acceptance testing; and 3\. The separation of development and testing environments from the production environment. 

**5.23 Smart Contracts** 

The development of smart contracts must be subject to secure development practices (see section 5.22). In addition, smart contracts should be subject to:  

1\. Benchmarking against a smart contract-specific vulnerability standard (e.g., the Smart Contract Weakness Classification Registry); 

2\. A best practice security assessment relevant to the blockchain environment;   
3\. A review of implementation risks \- intrinsic errors that result in unintended smart contract behaviour (e.g., unnecessary functionality that may add vulnerabilities to code, enabling front running transactions; and 

4\. A review of design risks \- system features that are exploited to alter intended smart contract behaviour (e.g., lack of privacy). 

An assessment of the security testing required must be completed before any new smart contracts are deployed. Any changes to smart contracts must also be assessed to determine what level of security testing  is required. 

**5.24 DLT/Blockchain Security**  

The use of Blockchain services must be risk-assessed. Services interfacing with blockchain should be  subject to best-practice security controls to include:  

• Enforce identity and access controls to access the blockchain solution and data • Use privileged access management practices for escalated actions 

• Use Application Programming Interface (API) security best practices to safeguard API-based transactions 

• Secure communications both internally and externally using transport layer security • Use strong cryptographic key/certificate management 

• Have a security incident and event management capability

13   
PUBLIC PUBLIC   
**5.25 Logging and Monitoring** 

DABs must complete an assessment of their logging and monitoring requirements. The following  controls should be considered as part of this review: 

1\. System event logs must be retained and stored in accordance with business and regulatory  requirements, taking into account system criticality; 

2\. Where logs contain personal data, they must be treated in accordance with the relevant privacy  law requirements; 

3\. All security logs must be protected from unauthorised access, disclosure, modification or  destruction; 

4\. Anomalous activity must be detected and investigated in order to understand the potential risk  to the network; 

5\. Security events must be monitored to facilitate the prompt detection of malicious activity; and 6\. Data that allows for the complete and accurate reconstruction of all financial transactions and  accounting must be maintained. 

**5.26 Use of Cryptography** 

DABs must evaluate cryptographic implementations and ensure that only cryptographic modules based  on authoritative standards and reputable protocols are installed. The strength of cryptography depends  not only on the algorithm and key size but also on implementation. Testing should be conducted before  any cryptographic services go into production to identify security issues. 

**5.27 Physical Security Requirements of Storage Facilities** 

A risk assessment should take place to assess what assets are stored at each storage facility and what associated physical controls are required. DABs must demonstrate that all storage facilities are equipped to an appropriate industry standard. 

**VI. SECTION III – RESPONSE AND RECOVERY CONTROLS** 

**6.1 Disaster Recovery (DR) and Business Continuity Planning (BCP)** 

DABs must implement effective BCP and DR policies and procedures to include: 

1\. Regular documented business impact analysis exercises to determine the criticality of business  process, recovery criticality and the likely impact resulting from different disaster scenarios; and 2\. BCP and DR plans must be tested at least annually. These tests must be documented and any  issues identified and tracked for remediation. 

**VII. IMPLEMENTATION** 

The Code comes into force on 1 January 2024, and DABs are required to be in compliance by 30 June  2024\.

14   
PUBLIC PUBLIC   
**VIII. GLOSSARY** 

**Business Continuity Planning (BCP):** The process of creating systems of prevention and recovery to deal with potential threats to a registrant. 

**Bring Your Own Device (BYOD):** Bring your own device refers to employees using their personal devices  to connect to their organisational networks and access work-related systems. 

**Chief Information Security Officer (CISO):** The senior executive, by whatever title called, appointed by  the registrant to oversee and implement its cyber risk programme and enforce its cyber risk policies. 

**Computer Security Incident Response Team (CSIRT):** A CSIRT is an organisation that investigates,  manages and responds to computer security incidents. 

**Distributed Denial Of Service (DDOS):** DDOS is a type of Denial of Service (DOS) attack where multiple  compromised systems are used to attack a target. 

**Data Loss Prevention (DLP):** DLP is the practice of detecting and preventing data breaches, exfiltration,  or unwanted destruction of sensitive data. 

**Enhanced security zone:** An enhanced security zone (sometimes referred to as a perimeter network or  screened subnet) is a physical or logical subnetwork that contains and exposes an organisation's external facing services to an untrusted network, usually a larger network such as the internet. 

**Information asset:** An asset is any data, device or other component of the environment that supports  information-related activities. 

**Mobile device:** Refers to any portable device (i.e., a cellphone, smartphone, tablet or laptop device). 

**Personally Identifiable Information (PII):** PII is any data that could potentially identify a specific individual. Any information that can be used to distinguish one person from another and can be used for de anonymising anonymous data can be considered PII. 

**Secure Development Lifecycle (SDLC):** A document outlining secure application development  practices.

15 

[image1]: <data:image/png;base64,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>

