[![Artifacts](assets/images/home.png)](https://openelis-global.org/)

[![FHIR website](assets/images/fire.png)](https://hl7.org/fhir/)

OpenELIS Global FHIR Implementation Guide\
0.2.2 - ci-build ![International flag](../assets/images/001.svg "International")

[FHIR](http://hl7.org/fhir/R4/index.html)

- [Home](index.html)
- [Workflows](workflows.html)
- [FHIR API](api.html)
- [Identifiers & URLs](identifiers.html)
- [Artifacts](artifacts.html)
- [Known Issues](known-issues.html)
- [Documentation](https://uwdigi.atlassian.net/wiki/spaces/oeg/pages/1683488769/FHIR+Implementation+Guide)

- [**Table of Contents**](toc.html)
- [**Artifacts Summary**](artifacts.html)
- **Lab Order Request ServiceRequest (EMR to OpenELIS)**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-lab-order-request-service-request-definitions.html)
- [Mappings](StructureDefinition-openelis-lab-order-request-service-request-mappings.html)
- [Examples](StructureDefinition-openelis-lab-order-request-service-request-examples.html)
- [XML](StructureDefinition-openelis-lab-order-request-service-request.profile.xml.html)
- [JSON](StructureDefinition-openelis-lab-order-request-service-request.profile.json.html)
- [TTL](StructureDefinition-openelis-lab-order-request-service-request.profile.ttl.html)

## Resource Profile: Lab Order Request ServiceRequest (EMR to OpenELIS)

[TABLE]

A test ordered by an external system. OpenELIS matches the test or panel by the LOINC coding in ServiceRequest.code (TaskInterpreterImpl.createTestFromFHIR / createPanelFromFHIR). The OpenELIS test must be configured with the same LOINC code.

**Usages:**

- Refer to this Profile: [Lab Order Request Task (EMR to OpenELIS)](StructureDefinition-openelis-lab-order-request-task.html)
- Examples for this Profile: [ServiceRequest/24224471-e4bb-58c0-acbf-b6180b053e05](ServiceRequest-24224471-e4bb-58c0-acbf-b6180b053e05.html) and [ServiceRequest/35acd1d2-f076-5434-9105-683254702ff1](ServiceRequest-35acd1d2-f076-5434-9105-683254702ff1.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-lab-order-request-service-request.json)

### Formal Views of Profile Content

[Description Differentials, Snapshots, and other representations](http://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#structure-definitions).

- [Key Elements Table](#tabs-key)
- [Differential Table](#tabs-diff)
- [Snapshot Table](#tabs-snap)
- [Statistics/References](#tabs-summ)
- [All](#tabs-all)

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Codes (SNOMED CT)](http://hl7.org/fhir/R4/valueset-procedure-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest)

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority)

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding)

S This element must be supported.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc")

S This element must be supported.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[meta](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[language](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[text](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") ServiceRequest.[contained](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesCanonical](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.instantiatesCanonical "The URL pointing to a FHIR-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html) \| [PlanDefinition](http://hl7.org/fhir/R4/plandefinition.html))

Instantiates FHIR protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesUri](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.instantiatesUri "The URL pointing to an externally maintained protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Instantiates external protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([CarePlan](http://hl7.org/fhir/R4/careplan.html) \| [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html) \| [MedicationRequest](http://hl7.org/fhir/R4/medicationrequest.html))

What request fulfills\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[replaces](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.replaces "The request takes the place of the referenced completed or terminated request(s).")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

What request replaces\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Composite Request ID

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.Slices for coding.coding:loinc.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[version](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[display](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[userSelected](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[orderDetail](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.orderDetail "Additional details and instructions about the how the services are to be delivered.   For example, and order for a urinary catheter may have an order detail for an external or indwelling catheter, or an order for a bandage may require additional instructions specifying how the bandage should be applied.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Additional order information\
Binding: [ServiceRequestOrderDetailsCodes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html "http://hl7.org/fhir/ValueSet/servicerequest-orderdetail") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codified order entry details which are based on order context.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[quantity\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.quantity%5Bx%5D "An amount of service being requested which can be a quantity ( for example $1,500 home modification), a ratio ( for example, 20 half day visits per month), or a range (2.0 to 1.8 Gy per fraction).")

Σ This element is included in summaries.

0..1

Service amount

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[occurrence\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.occurrence%5Bx%5D "The date/time at which the requested service should occur.")

Σ This element is included in summaries.

0..1

When service should occur

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.occurrence\[x\].occurrenceDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrencePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrenceTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[asNeeded\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.asNeeded%5Bx%5D "If a CodeableConcept is present, it indicates the pre-condition for performing the service.  For example "pain", "on flare-up", etc.")

Σ This element is included in summaries.

0..1

Preconditions for service\
Binding: [SNOMEDCTMedicationAsNeededReasonCodes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html "http://hl7.org/fhir/ValueSet/medication-as-needed-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A coded concept identifying the pre-condition that should hold prior to performing a procedure. For example "pain", "on flare-up", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.asNeeded\[x\].asNeededBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.asNeeded\[x\].asNeededCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[performerType](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.performerType "Desired type of performer for doing the requested service.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Performer role\
Binding: [ParticipantRoles](http://hl7.org/fhir/R4/valueset-participant-role.html "http://hl7.org/fhir/ValueSet/participant-role") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates specific responsibility of an individual within the care team, such as "Primary physician", "Team coordinator", "Caregiver", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[performer](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.performer "The desired performer for doing the requested service.  For example, the surgeon, dermatopathologist, endoscopist, etc.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Requested performer\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[locationCode](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.locationCode "The preferred location(s) where the procedure should actually happen in coded or free text form. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested location\
Binding: [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html "http://terminology.hl7.org/ValueSet/v3-ServiceDeliveryLocationRoleType") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A location type where services are delivered.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Location](http://hl7.org/fhir/R4/location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[reasonCode](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.reasonCode "An explanation or justification for why this service is being requested in coded or textual form.   This is often for billing purposes.  May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Explanation/Justification for procedure or service\
Binding: [ProcedureReasonCodes](http://hl7.org/fhir/R4/valueset-procedure-reason.html "http://hl7.org/fhir/ValueSet/procedure-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis or problem codes justifying the reason for requesting the service investigation.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[reasonReference](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.reasonReference "Indicates another resource that provides a justification for why this service is being requested.   May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Condition](http://hl7.org/fhir/R4/condition.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html) \| [DocumentReference](http://hl7.org/fhir/R4/documentreference.html))

Explanation/Justification for service or service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[insurance](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be needed for delivering the requested service.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[supportingInfo](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.supportingInfo "Additional clinical information about the patient or specimen that may influence the services or their interpretations.     This information includes diagnosis, clinical findings and other observations.  In laboratory ordering these are typically referred to as "ask at order entry questions (AOEs)".  This includes observations explicitly requested by the producer (filler) to provide context or supporting information needed to complete the order. For example,  reporting the amount of inspired oxygen for blood gas measurements.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Additional clinical information\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[bodySite](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.bodySite "Anatomic location where the procedure should be performed. This is the target site.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Location on Body\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[patientInstruction](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.patientInstruction "Instructions in terms that are understood by the patient or consumer.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Patient or consumer-oriented instructions

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[relevantHistory](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.relevantHistory "Key events in the history of the request.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Provenance](http://hl7.org/fhir/R4/provenance.html))

Request provenance\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Category Codes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Codes (SNOMED CT)](http://hl7.org/fhir/R4/valueset-procedure-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.orderDetail | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Order Details Codes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.asNeeded\[x\] | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Medication As Needed Reason Codes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.performerType | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Participant Roles](http://hl7.org/fhir/R4/valueset-participant-role.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.locationCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| ServiceRequest.reasonCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Reason Codes](http://hl7.org/fhir/R4/valueset-procedure-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

**Summary**

Mandatory: 6 elements\
Must-Support: 11 elements

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of ServiceRequest.code.coding

**Key Elements View**

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Codes (SNOMED CT)](http://hl7.org/fhir/R4/valueset-procedure-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

**Differential View**

This structure is derived from [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest)

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority)

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding)

S This element must be supported.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc")

S This element must be supported.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

**Snapshot ViewView**

[Name](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "The logical name of the element")

[Flags](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Information about the use of the element")

[Card.](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Minimum and Maximum # of times the element can appear in the instance")

[Type](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Reference to the type of the element")

[Description & Constraints](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Additional information about the element")    

Filter:

![](tree-filter.png)

Bindings

\
Constraints

\
Obligations

\

[![doco](https://hl7.org/fhir/R4/help16.png)](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[meta](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[language](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[text](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") ServiceRequest.[contained](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[identifier](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesCanonical](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.instantiatesCanonical "The URL pointing to a FHIR-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html) \| [PlanDefinition](http://hl7.org/fhir/R4/plandefinition.html))

Instantiates FHIR protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesUri](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.instantiatesUri "The URL pointing to an externally maintained protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Instantiates external protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([CarePlan](http://hl7.org/fhir/R4/careplan.html) \| [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html) \| [MedicationRequest](http://hl7.org/fhir/R4/medicationrequest.html))

What request fulfills\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[replaces](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.replaces "The request takes the place of the referenced completed or terminated request(s).")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

What request replaces\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Composite Request ID

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.code.[Slices for coding](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.code.Slices for coding.[coding:loinc](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc "Slice loinc: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

LOINC code of the ordered test or panel. OpenELIS uses the first match.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[id](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.Slices for coding.coding:loinc.[extension](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[system](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://loinc.org

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[version](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[code](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[display](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.Slices for coding.coding:loinc.[userSelected](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.coding:loinc.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[orderDetail](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.orderDetail "Additional details and instructions about the how the services are to be delivered.   For example, and order for a urinary catheter may have an order detail for an external or indwelling catheter, or an order for a bandage may require additional instructions specifying how the bandage should be applied.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Additional order information\
Binding: [ServiceRequestOrderDetailsCodes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html "http://hl7.org/fhir/ValueSet/servicerequest-orderdetail") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codified order entry details which are based on order context.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[quantity\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.quantity%5Bx%5D "An amount of service being requested which can be a quantity ( for example $1,500 home modification), a ratio ( for example, 20 half day visits per month), or a range (2.0 to 1.8 Gy per fraction).")

Σ This element is included in summaries.

0..1

Service amount

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Location](http://hl7.org/fhir/R4/location.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[occurrence\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.occurrence%5Bx%5D "The date/time at which the requested service should occur.")

Σ This element is included in summaries.

0..1

When service should occur

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.occurrence\[x\].occurrenceDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrencePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrenceTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[asNeeded\[x\]](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.asNeeded%5Bx%5D "If a CodeableConcept is present, it indicates the pre-condition for performing the service.  For example "pain", "on flare-up", etc.")

Σ This element is included in summaries.

0..1

Preconditions for service\
Binding: [SNOMEDCTMedicationAsNeededReasonCodes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html "http://hl7.org/fhir/ValueSet/medication-as-needed-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A coded concept identifying the pre-condition that should hold prior to performing a procedure. For example "pain", "on flare-up", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.asNeeded\[x\].asNeededBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.asNeeded\[x\].asNeededCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Device](http://hl7.org/fhir/R4/device.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[performerType](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.performerType "Desired type of performer for doing the requested service.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Performer role\
Binding: [ParticipantRoles](http://hl7.org/fhir/R4/valueset-participant-role.html "http://hl7.org/fhir/ValueSet/participant-role") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates specific responsibility of an individual within the care team, such as "Primary physician", "Team coordinator", "Caregiver", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[performer](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.performer "The desired performer for doing the requested service.  For example, the surgeon, dermatopathologist, endoscopist, etc.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Requested performer\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[locationCode](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.locationCode "The preferred location(s) where the procedure should actually happen in coded or free text form. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested location\
Binding: [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html "http://terminology.hl7.org/ValueSet/v3-ServiceDeliveryLocationRoleType") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A location type where services are delivered.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Location](http://hl7.org/fhir/R4/location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[reasonCode](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.reasonCode "An explanation or justification for why this service is being requested in coded or textual form.   This is often for billing purposes.  May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Explanation/Justification for procedure or service\
Binding: [ProcedureReasonCodes](http://hl7.org/fhir/R4/valueset-procedure-reason.html "http://hl7.org/fhir/ValueSet/procedure-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis or problem codes justifying the reason for requesting the service investigation.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[reasonReference](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.reasonReference "Indicates another resource that provides a justification for why this service is being requested.   May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Condition](http://hl7.org/fhir/R4/condition.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html) \| [DocumentReference](http://hl7.org/fhir/R4/documentreference.html))

Explanation/Justification for service or service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[insurance](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be needed for delivering the requested service.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[supportingInfo](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.supportingInfo "Additional clinical information about the patient or specimen that may influence the services or their interpretations.     This information includes diagnosis, clinical findings and other observations.  In laboratory ordering these are typically referred to as "ask at order entry questions (AOEs)".  This includes observations explicitly requested by the producer (filler) to provide context or supporting information needed to complete the order. For example,  reporting the amount of inspired oxygen for blood gas measurements.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Additional clinical information\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[bodySite](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.bodySite "Anatomic location where the procedure should be performed. This is the target site.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Location on Body\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[patientInstruction](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.patientInstruction "Instructions in terms that are understood by the patient or consumer.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Patient or consumer-oriented instructions

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[relevantHistory](StructureDefinition-openelis-lab-order-request-service-request-definitions.html#ServiceRequest.relevantHistory "Key events in the history of the request.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Provenance](http://hl7.org/fhir/R4/provenance.html))

Request provenance\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Category Codes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Codes (SNOMED CT)](http://hl7.org/fhir/R4/valueset-procedure-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.orderDetail | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Order Details Codes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.asNeeded\[x\] | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Medication As Needed Reason Codes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.performerType | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Participant Roles](http://hl7.org/fhir/R4/valueset-participant-role.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.locationCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| ServiceRequest.reasonCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Procedure Reason Codes](http://hl7.org/fhir/R4/valueset-procedure-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

**Summary**

Mandatory: 6 elements\
Must-Support: 11 elements

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of ServiceRequest.code.coding

 

Other representations of profile: [CSV](../StructureDefinition-openelis-lab-order-request-service-request.csv), [Excel](../StructureDefinition-openelis-lab-order-request-service-request.xlsx), [Schematron](../StructureDefinition-openelis-lab-order-request-service-request.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
