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
- **OpenELIS ServiceRequest**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-service-request-definitions.html)
- [Mappings](StructureDefinition-openelis-service-request-mappings.html)
- [Examples](StructureDefinition-openelis-service-request-examples.html)
- [XML](StructureDefinition-openelis-service-request.profile.xml.html)
- [JSON](StructureDefinition-openelis-service-request.profile.json.html)
- [TTL](StructureDefinition-openelis-service-request.profile.ttl.html)

## Resource Profile: OpenELIS ServiceRequest

[TABLE]

One ordered test (an OpenELIS Analysis) as OpenELIS produces it (ServiceRequestTransformServiceImpl) and serves it from /fhir/ServiceRequest. The id is the Analysis UUID. The DiagnosticReport for the same test has the same id.

**Usages:**

- Refer to this Profile: [OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html), [OpenELIS Observation](StructureDefinition-openelis-observation.html), [OpenELIS Order Task](StructureDefinition-openelis-order-task.html), [OpenELIS Referral Task](StructureDefinition-openelis-referral-task.html) and [OpenELIS Specimen](StructureDefinition-openelis-specimen.html)
- Examples for this Profile: [ServiceRequest/3b2c3407-5430-5878-9c61-c4c9b9c013c4](ServiceRequest-3b2c3407-5430-5878-9c61-c4c9b9c013c4.html), [ServiceRequest/48549f60-c400-5510-97da-2e2497627e81](ServiceRequest-48549f60-c400-5510-97da-2e2497627e81.html) and [ServiceRequest/6a1d0f52-1399-4c6e-9b2a-0e3f4d5c6b7a](ServiceRequest-6a1d0f52-1399-4c6e-9b2a-0e3f4d5c6b7a.html)
- CapabilityStatements using this Profile: [OpenELIS Global FHIR REST server](CapabilityStatement-OpenELISFhirServer.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-service-request.json)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

S This element must be supported. Σ This element is included in summaries.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.identifier:analysisUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Category Codes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest)

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition)

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category)

S This element must be supported.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding)

S This element must be supported.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text)

S This element must be supported.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn)

S This element must be supported.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note)

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[meta](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[language](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") ServiceRequest.[contained](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.Slices for identifier.identifier:analysisUuid.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:analysisUuid.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesCanonical](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.instantiatesCanonical "The URL pointing to a FHIR-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html) \| [PlanDefinition](http://hl7.org/fhir/R4/plandefinition.html))

Instantiates FHIR protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesUri](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.instantiatesUri "The URL pointing to an externally maintained protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Instantiates external protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[replaces](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.replaces "The request takes the place of the referenced completed or terminated request(s).")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

What request replaces\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.requisition.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.requisition.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.requisition.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.requisition.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[orderDetail](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.orderDetail "Additional details and instructions about the how the services are to be delivered.   For example, and order for a urinary catheter may have an order detail for an external or indwelling catheter, or an order for a bandage may require additional instructions specifying how the bandage should be applied.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Additional order information\
Binding: [ServiceRequestOrderDetailsCodes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html "http://hl7.org/fhir/ValueSet/servicerequest-orderdetail") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codified order entry details which are based on order context.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[quantity\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.quantity%5Bx%5D "An amount of service being requested which can be a quantity ( for example $1,500 home modification), a ratio ( for example, 20 half day visits per month), or a range (2.0 to 1.8 Gy per fraction).")

Σ This element is included in summaries.

0..1

Service amount

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[occurrence\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.occurrence%5Bx%5D "The date/time at which the requested service should occur.")

Σ This element is included in summaries.

0..1

When service should occur

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.occurrence\[x\].occurrenceDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrencePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrenceTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[asNeeded\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.asNeeded%5Bx%5D "If a CodeableConcept is present, it indicates the pre-condition for performing the service.  For example "pain", "on flare-up", etc.")

Σ This element is included in summaries.

0..1

Preconditions for service\
Binding: [SNOMEDCTMedicationAsNeededReasonCodes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html "http://hl7.org/fhir/ValueSet/medication-as-needed-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A coded concept identifying the pre-condition that should hold prior to performing a procedure. For example "pain", "on flare-up", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.asNeeded\[x\].asNeededBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.asNeeded\[x\].asNeededCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

S This element must be supported. Σ This element is included in summaries.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[performerType](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.performerType "Desired type of performer for doing the requested service.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Performer role\
Binding: [ParticipantRoles](http://hl7.org/fhir/R4/valueset-participant-role.html "http://hl7.org/fhir/ValueSet/participant-role") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates specific responsibility of an individual within the care team, such as "Primary physician", "Team coordinator", "Caregiver", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[performer](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.performer "The desired performer for doing the requested service.  For example, the surgeon, dermatopathologist, endoscopist, etc.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Requested performer\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[locationCode](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationCode "The preferred location(s) where the procedure should actually happen in coded or free text form. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested location\
Binding: [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html "http://terminology.hl7.org/ValueSet/v3-ServiceDeliveryLocationRoleType") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A location type where services are delivered.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[reasonCode](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.reasonCode "An explanation or justification for why this service is being requested in coded or textual form.   This is often for billing purposes.  May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Explanation/Justification for procedure or service\
Binding: [ProcedureReasonCodes](http://hl7.org/fhir/R4/valueset-procedure-reason.html "http://hl7.org/fhir/ValueSet/procedure-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis or problem codes justifying the reason for requesting the service investigation.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[reasonReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.reasonReference "Indicates another resource that provides a justification for why this service is being requested.   May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Condition](http://hl7.org/fhir/R4/condition.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html) \| [DocumentReference](http://hl7.org/fhir/R4/documentreference.html))

Explanation/Justification for service or service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[insurance](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be needed for delivering the requested service.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[supportingInfo](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.supportingInfo "Additional clinical information about the patient or specimen that may influence the services or their interpretations.     This information includes diagnosis, clinical findings and other observations.  In laboratory ordering these are typically referred to as "ask at order entry questions (AOEs)".  This includes observations explicitly requested by the producer (filler) to provide context or supporting information needed to complete the order. For example,  reporting the amount of inspired oxygen for blood gas measurements.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Additional clinical information\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[bodySite](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.bodySite "Anatomic location where the procedure should be performed. This is the target site.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Location on Body\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[patientInstruction](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.patientInstruction "Instructions in terms that are understood by the patient or consumer.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Patient or consumer-oriented instructions

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[relevantHistory](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.relevantHistory "Key events in the history of the request.")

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
| ServiceRequest.identifier:analysisUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:analysisUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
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

Mandatory: 10 elements(2 nested mandatory elements)\
Must-Support: 18 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Site Location (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-site-location)](StructureDefinition-openelis-site-location.html)
- [OpenELIS Practitioner (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-practitioner)](StructureDefinition-openelis-practitioner.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of ServiceRequest.identifier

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

S This element must be supported. Σ This element is included in summaries.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| ServiceRequest.identifier:analysisUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Service Request Category Codes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest)

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition)

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category)

S This element must be supported.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding)

S This element must be supported.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text)

S This element must be supported.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn)

S This element must be supported.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note)

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [ServiceRequest](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest "A record of a request for service such as diagnostic investigations, treatments, or operations to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html)

A request for a service to be performed\
Constraints: prr-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[meta](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[implicitRules](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[language](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") ServiceRequest.[contained](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") ServiceRequest.[modifierExtension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") ServiceRequest.[Slices for identifier](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier "Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifiers assigned to this order\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:analysisUuid](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid "Slice analysisUuid: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS Analysis UUID (equals ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.Slices for identifier.identifier:analysisUuid.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysis_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:analysisUuid.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:analysisUuid.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:analysisUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") ServiceRequest.Slices for identifier.[identifier:facility](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility "Slice facility: Identifiers assigned to this order instance by the orderer and/or the receiver and/or order fulfiller.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") ServiceRequest.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesCanonical](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.instantiatesCanonical "The URL pointing to a FHIR-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html) \| [PlanDefinition](http://hl7.org/fhir/R4/plandefinition.html))

Instantiates FHIR protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[instantiatesUri](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.instantiatesUri "The URL pointing to an externally maintained protocol, guideline, orderset or other definition that is adhered to in whole or in part by this ServiceRequest.")

Σ This element is included in summaries.

0..\*

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Instantiates external protocol or definition\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[basedOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.basedOn "Plan/proposal/order fulfilled by this request.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

The external order (FHIR electronic orders only)\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[replaces](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.replaces "The request takes the place of the referenced completed or terminated request(s).")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ServiceRequest](http://hl7.org/fhir/R4/servicerequest.html))

What request replaces\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[requisition](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition "A shared identifier common to all service requests that were authorized more or less simultaneously by a single author, representing the composite or group identifier.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Lab (accession) number of the order

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.requisition.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[use](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.requisition.[type](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[system](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/samp_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.requisition.[value](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.requisition.[period](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.requisition.[assigner](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requisition.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[status](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.status "The status of the order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| active \| on-hold \| revoked \| completed \| entered-in-error \| unknown\
Binding: [RequestStatus](http://hl7.org/fhir/R4/valueset-request-status.html "http://hl7.org/fhir/ValueSet/request-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of a service order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[intent](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.intent "Whether the request is a proposal, plan, an original order or a reflex order.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

proposal \| plan \| directive \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [RequestIntent](http://hl7.org/fhir/R4/valueset-request-intent.html "http://hl7.org/fhir/ValueSet/request-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The kind of service request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[category](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.category "A code that classifies the service for searching, sorting and display purposes (e.g. "Surgical Procedure").")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of service\
Binding: [ServiceRequestCategoryCodes](http://hl7.org/fhir/R4/valueset-servicerequest-category.html "http://hl7.org/fhir/ValueSet/servicerequest-category") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Classification of the requested service.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[priority](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.priority "Indicates how quickly the ServiceRequest should be addressed with respect to other requests.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the level of importance to be assigned to actioning the request.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[doNotPerform](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.doNotPerform "Set this to true if the record is saying that the service/procedure should NOT be performed.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

True if service/procedure should not be performed

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") ServiceRequest.[code](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code "A code that identifies a particular service (i.e., procedure, diagnostic investigation, or panel of investigations) that have been requested.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

What is being requested/ordered\
Binding: [ProcedureCodes(SNOMEDCT)](http://hl7.org/fhir/R4/valueset-procedure-code.html "http://hl7.org/fhir/ValueSet/procedure-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for tests or services that can be carried out by a designated individual, organization or healthcare service. For laboratory, LOINC is [preferred](http://hl7.org/fhir/R4/terminologies.html#preferred).

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[id](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") ServiceRequest.code.[extension](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.code.[coding](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.code.[text](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[orderDetail](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.orderDetail "Additional details and instructions about the how the services are to be delivered.   For example, and order for a urinary catheter may have an order detail for an external or indwelling catheter, or an order for a bandage may require additional instructions specifying how the bandage should be applied.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( prr-1 )")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Additional order information\
Binding: [ServiceRequestOrderDetailsCodes](http://hl7.org/fhir/R4/valueset-servicerequest-orderdetail.html "http://hl7.org/fhir/ValueSet/servicerequest-orderdetail") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codified order entry details which are based on order context.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[quantity\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.quantity%5Bx%5D "An amount of service being requested which can be a quantity ( for example $1,500 home modification), a ratio ( for example, 20 half day visits per month), or a range (2.0 to 1.8 Gy per fraction).")

Σ This element is included in summaries.

0..1

Service amount

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.quantity\[x\].quantityRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[subject](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.subject "On whom or what the service is to be performed. This is usually a human patient, but can also be requested on animals, groups of humans or animals, devices such as dialysis machines, or even locations (typically for environmental scans).")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html) \| [OpenELIS Site Location](StructureDefinition-openelis-site-location.html) \| [Group](http://hl7.org/fhir/R4/group.html))

Individual or Entity the service is ordered for

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[encounter](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.encounter "An encounter that provides additional information about the healthcare context in which this request is made.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Encounter in which the request was created

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[occurrence\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.occurrence%5Bx%5D "The date/time at which the requested service should occur.")

Σ This element is included in summaries.

0..1

When service should occur

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.occurrence\[x\].occurrenceDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrencePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.occurrence\[x\].occurrenceTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") ServiceRequest.[asNeeded\[x\]](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.asNeeded%5Bx%5D "If a CodeableConcept is present, it indicates the pre-condition for performing the service.  For example "pain", "on flare-up", etc.")

Σ This element is included in summaries.

0..1

Preconditions for service\
Binding: [SNOMEDCTMedicationAsNeededReasonCodes](http://hl7.org/fhir/R4/valueset-medication-as-needed-reason.html "http://hl7.org/fhir/ValueSet/medication-as-needed-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A coded concept identifying the pre-condition that should hold prior to performing a procedure. For example "pain", "on flare-up", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.asNeeded\[x\].asNeededBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") ServiceRequest.asNeeded\[x\].asNeededCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[authoredOn](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.authoredOn "When the request transitioned to being actionable.")

S This element must be supported. Σ This element is included in summaries.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Date request signed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[requester](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.requester "The individual who initiated the request and has responsibility for its activation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Practitioner](StructureDefinition-openelis-practitioner.html))

Who/what is requesting service

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[performerType](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.performerType "Desired type of performer for doing the requested service.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Performer role\
Binding: [ParticipantRoles](http://hl7.org/fhir/R4/valueset-participant-role.html "http://hl7.org/fhir/ValueSet/participant-role") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates specific responsibility of an individual within the care team, such as "Primary physician", "Team coordinator", "Caregiver", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[performer](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.performer "The desired performer for doing the requested service.  For example, the surgeon, dermatopathologist, endoscopist, etc.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Requested performer\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[locationCode](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationCode "The preferred location(s) where the procedure should actually happen in coded or free text form. E.g. at home or nursing day care center.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested location\
Binding: [ServiceDeliveryLocationRoleType](http://terminology.hl7.org/7.4.0/ValueSet-v3-ServiceDeliveryLocationRoleType.html "http://terminology.hl7.org/ValueSet/v3-ServiceDeliveryLocationRoleType") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): A location type where services are delivered.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[locationReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.locationReference "A reference to the the preferred location(s) where the procedure should actually happen. E.g. at home or nursing day care center.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Site Location](StructureDefinition-openelis-site-location.html))

Requested location\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[reasonCode](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.reasonCode "An explanation or justification for why this service is being requested in coded or textual form.   This is often for billing purposes.  May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Explanation/Justification for procedure or service\
Binding: [ProcedureReasonCodes](http://hl7.org/fhir/R4/valueset-procedure-reason.html "http://hl7.org/fhir/ValueSet/procedure-reason") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis or problem codes justifying the reason for requesting the service investigation.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[reasonReference](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.reasonReference "Indicates another resource that provides a justification for why this service is being requested.   May relate to the resources referred to in `supportingInfo`.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Condition](http://hl7.org/fhir/R4/condition.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html) \| [DocumentReference](http://hl7.org/fhir/R4/documentreference.html))

Explanation/Justification for service or service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[insurance](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be needed for delivering the requested service.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[supportingInfo](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.supportingInfo "Additional clinical information about the patient or specimen that may influence the services or their interpretations.     This information includes diagnosis, clinical findings and other observations.  In laboratory ordering these are typically referred to as "ask at order entry questions (AOEs)".  This includes observations explicitly requested by the producer (filler) to provide context or supporting information needed to complete the order. For example,  reporting the amount of inspired oxygen for blood gas measurements.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Additional clinical information\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[specimen](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.specimen "One or more specimens that the laboratory procedure will use.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Procedure Samples\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[bodySite](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.bodySite "Anatomic location where the procedure should be performed. This is the target site.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Location on Body\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") ServiceRequest.[note](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.note "Any other notes and comments made about the service request. For example, internal billing notes.")

S This element must be supported.

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") ServiceRequest.[patientInstruction](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.patientInstruction "Instructions in terms that are understood by the patient or consumer.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Patient or consumer-oriented instructions

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") ServiceRequest.[relevantHistory](StructureDefinition-openelis-service-request-definitions.html#ServiceRequest.relevantHistory "Key events in the history of the request.")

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
| ServiceRequest.identifier:analysisUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:analysisUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| ServiceRequest.requisition.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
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

Mandatory: 10 elements(2 nested mandatory elements)\
Must-Support: 18 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Site Location (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-site-location)](StructureDefinition-openelis-site-location.html)
- [OpenELIS Practitioner (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-practitioner)](StructureDefinition-openelis-practitioner.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of ServiceRequest.identifier

 

Other representations of profile: [CSV](../StructureDefinition-openelis-service-request.csv), [Excel](../StructureDefinition-openelis-service-request.xlsx), [Schematron](../StructureDefinition-openelis-service-request.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
