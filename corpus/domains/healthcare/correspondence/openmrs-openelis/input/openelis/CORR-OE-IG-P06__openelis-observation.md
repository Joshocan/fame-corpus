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
- **OpenELIS Observation**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-observation-definitions.html)
- [Mappings](StructureDefinition-openelis-observation-mappings.html)
- [Examples](StructureDefinition-openelis-observation-examples.html)
- [XML](StructureDefinition-openelis-observation.profile.xml.html)
- [JSON](StructureDefinition-openelis-observation.profile.json.html)
- [TTL](StructureDefinition-openelis-observation.profile.ttl.html)

## Resource Profile: OpenELIS Observation

[TABLE]

One result value as OpenELIS produces it (ObservationTransformServiceImpl) and serves it from /fhir/Observation. A multi-component test produces one Observation per component.

**Usages:**

- Refer to this Profile: [OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html)
- Examples for this Profile: [Observation/8330c79d-ccd9-5ef4-876d-2b176e5e86a5](Observation-8330c79d-ccd9-5ef4-876d-2b176e5e86a5.html) and [Observation/b73bf11f-06ff-55ad-935d-476bc270350a](Observation-b73bf11f-06ff-55ad-935d-476bc270350a.html)
- CapabilityStatements using this Profile: [OpenELIS Global FHIR REST server](CapabilityStatement-OpenELISFhirServer.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-observation.json)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation "Measurements and simple assertions made about a patient, device or other subject.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6, obs-7 )")

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions\
Constraints: obs-6, obs-7\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[implicitRules](StructureDefinition-openelis-observation-definitions.html#Observation.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier "A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn "A plan, proposal or order that is fulfilled in whole or in part by this event.  For example, a MedicationRequest may require a patient to have laboratory test performed before  it is dispensed.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status "The status of the result value.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +\
Binding: [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html "http://hl7.org/fhir/ValueSet/observation-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status of an observation.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code "Describes what was observed. Sometimes this is called the observation "name".")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject "The patient, or group of patients, location, or device this observation is about and into whose record the observation is placed. If the actual focus of the observation is different from the subject (or a sample of, part, or region of the subject), the `focus` element or the `code` itself specifies the actual focus of the observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D "The time or time-period the observed value is asserted as being true. For biological subjects - e.g. human patients - this is usually called the "physiologically relevant time". This is usually either the time of the procedure or of specimen collection, but very often the source of the date/time is not known, only the date/time itself.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued "The date and time this version of the observation was made available to providers, typically after the results have been reviewed and verified.")

S This element must be supported. Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer "Who was responsible for asserting the observed value as "true".")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

Actual result\
Slice: Unordered, Closed by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity: The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[comparator](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.comparator "How the value should be understood and represented - whether the actual value is greater or less than the stated value due to measurement issues; e.g. if the comparator is "<" , then the real value is < stated value.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

\< \| \<= \| \>= \| \> - how to understand the value\
Binding: [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html "http://hl7.org/fhir/ValueSet/quantity-comparator") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): How the Quantity should be understood and represented.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit "A human-readable form of the unit.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen "The specimen that was used when this observation was made.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device "The device used to generate the observation data.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Observation.identifier:resultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.value\[x\]:valueQuantity.​comparator | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Observation](http://hl7.org/fhir/R4/observation.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation)

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding)

S This element must be supported.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued)

S This element must be supported.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D)

S This element must be supported.

0..1

Actual result\
Slice: Unordered, Open by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity")

S This element must be supported.

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit)

S This element must be supported.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation "Measurements and simple assertions made about a patient, device or other subject.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6, obs-7 )")

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions\
Constraints: obs-6, obs-7\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[meta](StructureDefinition-openelis-observation-definitions.html#Observation.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[implicitRules](StructureDefinition-openelis-observation-definitions.html#Observation.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[language](StructureDefinition-openelis-observation-definitions.html#Observation.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[text](StructureDefinition-openelis-observation-definitions.html#Observation.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Observation.[contained](StructureDefinition-openelis-observation-definitions.html#Observation.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier "A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[id](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for identifier.identifier:resultUuid.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:resultUuid.[type](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:resultUuid.[period](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:resultUuid.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn "A plan, proposal or order that is fulfilled in whole or in part by this event.  For example, a MedicationRequest may require a patient to have laboratory test performed before  it is dispensed.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[partOf](StructureDefinition-openelis-observation-definitions.html#Observation.partOf "A larger event of which this particular Observation is a component or step.  For example,  an observation as part of a procedure.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([MedicationAdministration](http://hl7.org/fhir/R4/medicationadministration.html) \| [MedicationDispense](http://hl7.org/fhir/R4/medicationdispense.html) \| [MedicationStatement](http://hl7.org/fhir/R4/medicationstatement.html) \| [Procedure](http://hl7.org/fhir/R4/procedure.html) \| [Immunization](http://hl7.org/fhir/R4/immunization.html) \| [ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html))

Part of referenced event\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status "The status of the result value.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +\
Binding: [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html "http://hl7.org/fhir/ValueSet/observation-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status of an observation.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[category](StructureDefinition-openelis-observation-definitions.html#Observation.category "A code that classifies the general type of observation being made.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of type of observation\
Binding: [ObservationCategoryCodes](http://hl7.org/fhir/R4/valueset-observation-category.html "http://hl7.org/fhir/ValueSet/observation-category") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes for high level observation categories.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code "Describes what was observed. Sometimes this is called the observation "name".")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.code.[id](StructureDefinition-openelis-observation-definitions.html#Observation.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.code.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Observation.code.[text](StructureDefinition-openelis-observation-definitions.html#Observation.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject "The patient, or group of patients, location, or device this observation is about and into whose record the observation is placed. If the actual focus of the observation is different from the subject (or a sample of, part, or region of the subject), the `focus` element or the `code` itself specifies the actual focus of the observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[focus](StructureDefinition-openelis-observation-definitions.html#Observation.focus "The actual focus of an observation when it is not the patient of record representing something or someone associated with the patient such as a spouse, parent, fetus, or donor. For example, fetus observations in a mother's record.  The focus of an observation could also be an existing condition,  an intervention, the subject's diet,  another observation of the subject,  or a body structure such as tumor or implanted device.   An example use case would be using the Observation resource to capture whether the mother is trained to change her child's tracheostomy tube. In this example, the child is the patient of record and the mother is the focus.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

What the observation is about, when it is not about the subject of record\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[encounter](StructureDefinition-openelis-observation-definitions.html#Observation.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) during which this observation is made.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Healthcare event during which this observation is made

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D "The time or time-period the observed value is asserted as being true. For biological subjects - e.g. human patients - this is usually called the "physiologically relevant time". This is usually either the time of the procedure or of specimen collection, but very often the source of the date/time is not known, only the date/time itself.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued "The date and time this version of the observation was made available to providers, typically after the results have been reviewed and verified.")

S This element must be supported. Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer "Who was responsible for asserting the observed value as "true".")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

Actual result\
Slice: Unordered, Closed by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity: The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[id](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[value](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.value "The value of the measured amount. The value includes an implicit precision in the presentation of the value.")

Σ This element is included in summaries.

0..1

[decimal](http://hl7.org/fhir/R4/datatypes.html#decimal)

Numerical value (with implicit precision)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[comparator](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.comparator "How the value should be understood and represented - whether the actual value is greater or less than the stated value due to measurement issues; e.g. if the comparator is "<" , then the real value is < stated value.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

\< \| \<= \| \>= \| \> - how to understand the value\
Binding: [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html "http://hl7.org/fhir/ValueSet/quantity-comparator") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): How the Quantity should be understood and represented.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit "A human-readable form of the unit.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[system](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.system "The identification of the system that provides the coded form of the unit.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( qty-3 )")

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

System that defines coded unit form

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[code](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.code "A computer processable form of the unit in some unit representation system.")

Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Coded form of the unit

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[dataAbsentReason](StructureDefinition-openelis-observation-definitions.html#Observation.dataAbsentReason "Provides a reason why the expected value in the element Observation.value[x] is missing.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6 )")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why the result is missing\
Binding: [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html "http://hl7.org/fhir/ValueSet/data-absent-reason") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes specifying why the result (Observation.value\[x\]) is missing.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[interpretation](StructureDefinition-openelis-observation-definitions.html#Observation.interpretation "A categorical assessment of an observation value.  For example, high, low, normal.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

High, low, normal, etc.\
Binding: [ObservationInterpretationCodes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html "http://hl7.org/fhir/ValueSet/observation-interpretation") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes identifying interpretations of observations.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[note](StructureDefinition-openelis-observation-definitions.html#Observation.note "Comments about the observation or the results.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments about the observation\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[bodySite](StructureDefinition-openelis-observation-definitions.html#Observation.bodySite "Indicates the site on the subject's body where the observation was made (i.e. the target site).")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Observed body part\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[method](StructureDefinition-openelis-observation-definitions.html#Observation.method "Indicates the mechanism used to perform the observation.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

How it was done\
Binding: [ObservationMethods](http://hl7.org/fhir/R4/valueset-observation-methods.html "http://hl7.org/fhir/ValueSet/observation-methods") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Methods for simple observations.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen "The specimen that was used when this observation was made.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device "The device used to generate the observation data.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[referenceRange](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange "Guidance on how to interpret the value by comparison to a normal or recommended range.  Multiple reference ranges are interpreted as an "OR".   In other words, to represent two distinct target populations, two `referenceRange` elements would be used.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-3 )")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Provides guide for interpretation\
Constraints: obs-3\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.referenceRange.[id](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.referenceRange.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.referenceRange.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[low](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.low "The value of the low bound of the reference range.  The low bound of the reference range endpoint is inclusive of the value (e.g.  reference range is >=5 - <=9). If the low bound is omitted,  it is assumed to be meaningless (e.g. reference range is <=2.3).")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1, obs-3 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Low Range, if relevant\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[high](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.high "The value of the high bound of the reference range.  The high bound of the reference range endpoint is inclusive of the value (e.g.  reference range is >=5 - <=9). If the high bound is omitted,  it is assumed to be meaningless (e.g. reference range is >= 2.3).")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1, obs-3 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

High Range, if relevant\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[type](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.type "Codes to indicate the what part of the targeted reference population it applies to. For example, the normal or therapeutic range.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reference range qualifier\
Binding: [ObservationReferenceRangeMeaningCodes](http://hl7.org/fhir/R4/valueset-referencerange-meaning.html "http://hl7.org/fhir/ValueSet/referencerange-meaning") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Code for the meaning of a reference range.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[appliesTo](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.appliesTo "Codes to indicate the target population this reference range applies to.  For example, a reference range may be based on the normal population or a particular sex or race.  Multiple `appliesTo`  are interpreted as an "AND" of the target populations.  For example, to represent a target population of African American females, both a code of female and a code for African American would be used.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reference range population\
Binding: [ObservationReferenceRangeAppliesToCodes](http://hl7.org/fhir/R4/valueset-referencerange-appliesto.html "http://hl7.org/fhir/ValueSet/referencerange-appliesto") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying the population the reference range applies to.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[age](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.age "The age at which this reference range is applicable. This is a neonatal age (e.g. number of weeks at term) if the meaning says so.")

0..1

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

Applicable age range, if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Observation.referenceRange.[text](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.text "Text based reference range in an observation which may be used when a quantitative range is not appropriate for an observation.  An example would be a reference value of "Negative" or a list or table of "normals".")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Text based reference range in an observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[hasMember](StructureDefinition-openelis-observation-definitions.html#Observation.hasMember "This observation is a group observation (e.g. a battery, a panel of tests, a set of vital sign measurements) that includes the target as a member of the group.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Observation](http://hl7.org/fhir/R4/observation.html) \| [QuestionnaireResponse](http://hl7.org/fhir/R4/questionnaireresponse.html) \| [MolecularSequence](http://hl7.org/fhir/R4/molecularsequence.html))

Related resource that belongs to the Observation group\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[derivedFrom](StructureDefinition-openelis-observation-definitions.html#Observation.derivedFrom "The target resource that represents a measurement from which this observation value is derived. For example, a calculated anion gap or a fetal measurement based on an ultrasound image.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([DocumentReference](http://hl7.org/fhir/R4/documentreference.html) \| [ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html) \| [Media](http://hl7.org/fhir/R4/media.html) \| [QuestionnaireResponse](http://hl7.org/fhir/R4/questionnaireresponse.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [MolecularSequence](http://hl7.org/fhir/R4/molecularsequence.html))

Related measurements the observation is made from\

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Observation.[component](StructureDefinition-openelis-observation-definitions.html#Observation.component "Some observations have multiple component observations.  These component observations are expressed as separate code value pairs that share the same attributes.  Examples include systolic and diastolic component observations for blood pressure measurement and multiple component observations for genetics observations.")

Σ This element is included in summaries.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Component results\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.[id](StructureDefinition-openelis-observation-definitions.html#Observation.component.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.component.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.component.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.component.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.component.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[code](StructureDefinition-openelis-observation-definitions.html#Observation.component.code "Describes what was observed. Sometimes this is called the observation "code".")

Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of component observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") Observation.component.[value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.component.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

Σ This element is included in summaries.

0..1

Actual component result

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueInteger

[integer](http://hl7.org/fhir/R4/datatypes.html#integer)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueSampledData

[SampledData](http://hl7.org/fhir/R4/datatypes.html#SampledData)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueTime

[time](http://hl7.org/fhir/R4/datatypes.html#time)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valuePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[dataAbsentReason](StructureDefinition-openelis-observation-definitions.html#Observation.component.dataAbsentReason "Provides a reason why the expected value in the element Observation.component.value[x] is missing.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6 )")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why the component result is missing\
Binding: [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html "http://hl7.org/fhir/ValueSet/data-absent-reason") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes specifying why the result (Observation.value\[x\]) is missing.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[interpretation](StructureDefinition-openelis-observation-definitions.html#Observation.component.interpretation "A categorical assessment of an observation value.  For example, high, low, normal.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

High, low, normal, etc.\
Binding: [ObservationInterpretationCodes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html "http://hl7.org/fhir/ValueSet/observation-interpretation") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes identifying interpretations of observations.\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_resource.png "Resource") Observation.component.[referenceRange](StructureDefinition-openelis-observation-definitions.html#Observation.component.referenceRange "Guidance on how to interpret the value by comparison to a normal or recommended range.")

0..\*

See [referenceRange (Observation)](http://hl7.org/fhir/R4/observation.html#Observation.referenceRange "Observation.referenceRange")

Provides guide for interpretation of component result\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Observation.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:resultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:resultUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.category | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Observation Category Codes](http://hl7.org/fhir/R4/valueset-observation-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.value\[x\]:valueQuantity.​comparator | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.dataAbsentReason | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.interpretation | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [Observation Interpretation Codes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Observation Methods](http://hl7.org/fhir/R4/valueset-observation-methods.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.referenceRange.​type | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Observation Reference Range Meaning Codes](http://hl7.org/fhir/R4/valueset-referencerange-meaning.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.referenceRange.​appliesTo | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Observation Reference Range Applies To Codes](http://hl7.org/fhir/R4/valueset-referencerange-appliesto.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​dataAbsentReason | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​interpretation | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [Observation Interpretation Codes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Observation](http://hl7.org/fhir/R4/observation.html)

**Summary**

Mandatory: 5 elements(2 nested mandatory elements)\
Must-Support: 16 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)
- [OpenELIS Analyzer Device (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-analyzer-device)](StructureDefinition-openelis-analyzer-device.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Observation.identifier
- The element 1 is sliced based on the value of Observation.value\[x\]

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation "Measurements and simple assertions made about a patient, device or other subject.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6, obs-7 )")

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions\
Constraints: obs-6, obs-7\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[implicitRules](StructureDefinition-openelis-observation-definitions.html#Observation.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier "A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn "A plan, proposal or order that is fulfilled in whole or in part by this event.  For example, a MedicationRequest may require a patient to have laboratory test performed before  it is dispensed.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status "The status of the result value.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +\
Binding: [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html "http://hl7.org/fhir/ValueSet/observation-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status of an observation.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code "Describes what was observed. Sometimes this is called the observation "name".")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject "The patient, or group of patients, location, or device this observation is about and into whose record the observation is placed. If the actual focus of the observation is different from the subject (or a sample of, part, or region of the subject), the `focus` element or the `code` itself specifies the actual focus of the observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D "The time or time-period the observed value is asserted as being true. For biological subjects - e.g. human patients - this is usually called the "physiologically relevant time". This is usually either the time of the procedure or of specimen collection, but very often the source of the date/time is not known, only the date/time itself.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued "The date and time this version of the observation was made available to providers, typically after the results have been reviewed and verified.")

S This element must be supported. Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer "Who was responsible for asserting the observed value as "true".")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

Actual result\
Slice: Unordered, Closed by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity: The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[comparator](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.comparator "How the value should be understood and represented - whether the actual value is greater or less than the stated value due to measurement issues; e.g. if the comparator is "<" , then the real value is < stated value.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

\< \| \<= \| \>= \| \> - how to understand the value\
Binding: [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html "http://hl7.org/fhir/ValueSet/quantity-comparator") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): How the Quantity should be understood and represented.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit "A human-readable form of the unit.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen "The specimen that was used when this observation was made.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device "The device used to generate the observation data.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Observation.identifier:resultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.value\[x\]:valueQuantity.​comparator | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

**Differential View**

This structure is derived from [Observation](http://hl7.org/fhir/R4/observation.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation)

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding)

S This element must be supported.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued)

S This element must be supported.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D)

S This element must be supported.

0..1

Actual result\
Slice: Unordered, Open by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity")

S This element must be supported.

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit)

S This element must be supported.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Observation](StructureDefinition-openelis-observation-definitions.html#Observation "Measurements and simple assertions made about a patient, device or other subject.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6, obs-7 )")

0..\*

[Observation](http://hl7.org/fhir/R4/observation.html)

Measurements and simple assertions\
Constraints: obs-6, obs-7\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[id](StructureDefinition-openelis-observation-definitions.html#Observation.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[meta](StructureDefinition-openelis-observation-definitions.html#Observation.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[implicitRules](StructureDefinition-openelis-observation-definitions.html#Observation.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[language](StructureDefinition-openelis-observation-definitions.html#Observation.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[text](StructureDefinition-openelis-observation-definitions.html#Observation.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Observation.[contained](StructureDefinition-openelis-observation-definitions.html#Observation.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for identifier](StructureDefinition-openelis-observation-definitions.html#Observation.identifier "A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business Identifier for observation\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:resultUuid](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid "Slice resultUuid: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS result UUID (equals Observation.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[id](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for identifier.identifier:resultUuid.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:resultUuid.[type](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/result_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:resultUuid.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:resultUuid.[period](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:resultUuid.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:resultUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for identifier.[identifier:facility](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility "Slice facility: A unique identifier assigned to this observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Observation.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Observation.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-observation-definitions.html#Observation.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[basedOn](StructureDefinition-openelis-observation-definitions.html#Observation.basedOn "A plan, proposal or order that is fulfilled in whole or in part by this event.  For example, a MedicationRequest may require a patient to have laboratory test performed before  it is dispensed.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Fulfills plan, proposal or order\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[partOf](StructureDefinition-openelis-observation-definitions.html#Observation.partOf "A larger event of which this particular Observation is a component or step.  For example,  an observation as part of a procedure.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([MedicationAdministration](http://hl7.org/fhir/R4/medicationadministration.html) \| [MedicationDispense](http://hl7.org/fhir/R4/medicationdispense.html) \| [MedicationStatement](http://hl7.org/fhir/R4/medicationstatement.html) \| [Procedure](http://hl7.org/fhir/R4/procedure.html) \| [Immunization](http://hl7.org/fhir/R4/immunization.html) \| [ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html))

Part of referenced event\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[status](StructureDefinition-openelis-observation-definitions.html#Observation.status "The status of the result value.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| preliminary \| final \| amended +\
Binding: [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html "http://hl7.org/fhir/ValueSet/observation-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status of an observation.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[category](StructureDefinition-openelis-observation-definitions.html#Observation.category "A code that classifies the general type of observation being made.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Classification of type of observation\
Binding: [ObservationCategoryCodes](http://hl7.org/fhir/R4/valueset-observation-category.html "http://hl7.org/fhir/ValueSet/observation-category") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes for high level observation categories.\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[code](StructureDefinition-openelis-observation-definitions.html#Observation.code "Describes what was observed. Sometimes this is called the observation "name".")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.code.[id](StructureDefinition-openelis-observation-definitions.html#Observation.code.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.code.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.code.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.code.[coding](StructureDefinition-openelis-observation-definitions.html#Observation.code.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Observation.code.[text](StructureDefinition-openelis-observation-definitions.html#Observation.code.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[subject](StructureDefinition-openelis-observation-definitions.html#Observation.subject "The patient, or group of patients, location, or device this observation is about and into whose record the observation is placed. If the actual focus of the observation is different from the subject (or a sample of, part, or region of the subject), the `focus` element or the `code` itself specifies the actual focus of the observation.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Who and/or what the observation is about

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[focus](StructureDefinition-openelis-observation-definitions.html#Observation.focus "The actual focus of an observation when it is not the patient of record representing something or someone associated with the patient such as a spouse, parent, fetus, or donor. For example, fetus observations in a mother's record.  The focus of an observation could also be an existing condition,  an intervention, the subject's diet,  another observation of the subject,  or a body structure such as tumor or implanted device.   An example use case would be using the Observation resource to capture whether the mother is trained to change her child's tracheostomy tube. In this example, the child is the patient of record and the mother is the focus.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

What the observation is about, when it is not about the subject of record\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[encounter](StructureDefinition-openelis-observation-definitions.html#Observation.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) during which this observation is made.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Healthcare event during which this observation is made

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[effective\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.effective%5Bx%5D "The time or time-period the observed value is asserted as being true. For biological subjects - e.g. human patients - this is usually called the "physiologically relevant time". This is usually either the time of the procedure or of specimen collection, but very often the source of the date/time is not known, only the date/time itself.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Clinically relevant time/time-period for observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.[issued](StructureDefinition-openelis-observation-definitions.html#Observation.issued "The date and time this version of the observation was made available to providers, typically after the results have been reviewed and verified.")

S This element must be supported. Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

Date/Time this version was made available

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[performer](StructureDefinition-openelis-observation-definitions.html#Observation.performer "Who was responsible for asserting the observed value as "true".")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is responsible for the observation\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Observation.[Slices for value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

Actual result\
Slice: Unordered, Closed by type:\$this\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them Other type slices that contain no new information are not shown in this view

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_datatype.gif "Data Type") Observation.Slices for value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Observation.Slices for value\[x\].[value\[x\]:valueQuantity](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity "Slice valueQuantity: The information determined as a result of making the observation, if the information has a simple value.")

S This element must be supported. Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-7 )")

0..1

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

Actual result

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[id](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[value](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.value "The value of the measured amount. The value includes an implicit precision in the presentation of the value.")

Σ This element is included in summaries.

0..1

[decimal](http://hl7.org/fhir/R4/datatypes.html#decimal)

Numerical value (with implicit precision)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[comparator](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.comparator "How the value should be understood and represented - whether the actual value is greater or less than the stated value due to measurement issues; e.g. if the comparator is "<" , then the real value is < stated value.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

\< \| \<= \| \>= \| \> - how to understand the value\
Binding: [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html "http://hl7.org/fhir/ValueSet/quantity-comparator") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): How the Quantity should be understood and represented.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[unit](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.unit "A human-readable form of the unit.")

S This element must be supported. Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unit representation

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[system](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.system "The identification of the system that provides the coded form of the unit.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( qty-3 )")

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

System that defines coded unit form

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Observation.Slices for value\[x\].value\[x\]:valueQuantity.[code](StructureDefinition-openelis-observation-definitions.html#Observation.value%5Bx%5D:valueQuantity.code "A computer processable form of the unit in some unit representation system.")

Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Coded form of the unit

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[dataAbsentReason](StructureDefinition-openelis-observation-definitions.html#Observation.dataAbsentReason "Provides a reason why the expected value in the element Observation.value[x] is missing.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6 )")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why the result is missing\
Binding: [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html "http://hl7.org/fhir/ValueSet/data-absent-reason") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes specifying why the result (Observation.value\[x\]) is missing.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[interpretation](StructureDefinition-openelis-observation-definitions.html#Observation.interpretation "A categorical assessment of an observation value.  For example, high, low, normal.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

High, low, normal, etc.\
Binding: [ObservationInterpretationCodes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html "http://hl7.org/fhir/ValueSet/observation-interpretation") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes identifying interpretations of observations.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[note](StructureDefinition-openelis-observation-definitions.html#Observation.note "Comments about the observation or the results.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments about the observation\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[bodySite](StructureDefinition-openelis-observation-definitions.html#Observation.bodySite "Indicates the site on the subject's body where the observation was made (i.e. the target site).")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Observed body part\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.[method](StructureDefinition-openelis-observation-definitions.html#Observation.method "Indicates the mechanism used to perform the observation.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

How it was done\
Binding: [ObservationMethods](http://hl7.org/fhir/R4/valueset-observation-methods.html "http://hl7.org/fhir/ValueSet/observation-methods") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Methods for simple observations.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[specimen](StructureDefinition-openelis-observation-definitions.html#Observation.specimen "The specimen that was used when this observation was made.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimen used for this observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[device](StructureDefinition-openelis-observation-definitions.html#Observation.device "The device used to generate the observation data.")

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Analyzer Device](StructureDefinition-openelis-analyzer-device.html))

(Measurement) Device

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Observation.[referenceRange](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange "Guidance on how to interpret the value by comparison to a normal or recommended range.  Multiple reference ranges are interpreted as an "OR".   In other words, to represent two distinct target populations, two `referenceRange` elements would be used.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-3 )")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Provides guide for interpretation\
Constraints: obs-3\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.referenceRange.[id](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.referenceRange.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.referenceRange.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[low](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.low "The value of the low bound of the reference range.  The low bound of the reference range endpoint is inclusive of the value (e.g.  reference range is >=5 - <=9). If the low bound is omitted,  it is assumed to be meaningless (e.g. reference range is <=2.3).")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1, obs-3 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Low Range, if relevant\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[high](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.high "The value of the high bound of the reference range.  The high bound of the reference range endpoint is inclusive of the value (e.g.  reference range is >=5 - <=9). If the high bound is omitted,  it is assumed to be meaningless (e.g. reference range is >= 2.3).")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1, obs-3 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

High Range, if relevant\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[type](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.type "Codes to indicate the what part of the targeted reference population it applies to. For example, the normal or therapeutic range.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reference range qualifier\
Binding: [ObservationReferenceRangeMeaningCodes](http://hl7.org/fhir/R4/valueset-referencerange-meaning.html "http://hl7.org/fhir/ValueSet/referencerange-meaning") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Code for the meaning of a reference range.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[appliesTo](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.appliesTo "Codes to indicate the target population this reference range applies to.  For example, a reference range may be based on the normal population or a particular sex or race.  Multiple `appliesTo`  are interpreted as an "AND" of the target populations.  For example, to represent a target population of African American females, both a code of female and a code for African American would be used.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reference range population\
Binding: [ObservationReferenceRangeAppliesToCodes](http://hl7.org/fhir/R4/valueset-referencerange-appliesto.html "http://hl7.org/fhir/ValueSet/referencerange-appliesto") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying the population the reference range applies to.\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.referenceRange.[age](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.age "The age at which this reference range is applicable. This is a neonatal age (e.g. number of weeks at term) if the meaning says so.")

0..1

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

Applicable age range, if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Observation.referenceRange.[text](StructureDefinition-openelis-observation-definitions.html#Observation.referenceRange.text "Text based reference range in an observation which may be used when a quantitative range is not appropriate for an observation.  An example would be a reference value of "Negative" or a list or table of "normals".")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Text based reference range in an observation

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[hasMember](StructureDefinition-openelis-observation-definitions.html#Observation.hasMember "This observation is a group observation (e.g. a battery, a panel of tests, a set of vital sign measurements) that includes the target as a member of the group.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Observation](http://hl7.org/fhir/R4/observation.html) \| [QuestionnaireResponse](http://hl7.org/fhir/R4/questionnaireresponse.html) \| [MolecularSequence](http://hl7.org/fhir/R4/molecularsequence.html))

Related resource that belongs to the Observation group\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Observation.[derivedFrom](StructureDefinition-openelis-observation-definitions.html#Observation.derivedFrom "The target resource that represents a measurement from which this observation value is derived. For example, a calculated anion gap or a fetal measurement based on an ultrasound image.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([DocumentReference](http://hl7.org/fhir/R4/documentreference.html) \| [ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html) \| [Media](http://hl7.org/fhir/R4/media.html) \| [QuestionnaireResponse](http://hl7.org/fhir/R4/questionnaireresponse.html) \| [Observation](http://hl7.org/fhir/R4/observation.html) \| [MolecularSequence](http://hl7.org/fhir/R4/molecularsequence.html))

Related measurements the observation is made from\

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Observation.[component](StructureDefinition-openelis-observation-definitions.html#Observation.component "Some observations have multiple component observations.  These component observations are expressed as separate code value pairs that share the same attributes.  Examples include systolic and diastolic component observations for blood pressure measurement and multiple component observations for genetics observations.")

Σ This element is included in summaries.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Component results\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.[id](StructureDefinition-openelis-observation-definitions.html#Observation.component.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Observation.component.[extension](StructureDefinition-openelis-observation-definitions.html#Observation.component.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Observation.component.[modifierExtension](StructureDefinition-openelis-observation-definitions.html#Observation.component.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[code](StructureDefinition-openelis-observation-definitions.html#Observation.component.code "Describes what was observed. Sometimes this is called the observation "code".")

Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Type of component observation (code / type)\
Binding: [LOINCCodes](http://hl7.org/fhir/R4/valueset-observation-codes.html "http://hl7.org/fhir/ValueSet/observation-codes") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes identifying names of simple observations.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") Observation.component.[value\[x\]](StructureDefinition-openelis-observation-definitions.html#Observation.component.value%5Bx%5D "The information determined as a result of making the observation, if the information has a simple value.")

Σ This element is included in summaries.

0..1

Actual component result

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueInteger

[integer](http://hl7.org/fhir/R4/datatypes.html#integer)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valueSampledData

[SampledData](http://hl7.org/fhir/R4/datatypes.html#SampledData)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueTime

[time](http://hl7.org/fhir/R4/datatypes.html#time)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Observation.component.value\[x\].valueDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Observation.component.value\[x\].valuePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[dataAbsentReason](StructureDefinition-openelis-observation-definitions.html#Observation.component.dataAbsentReason "Provides a reason why the expected value in the element Observation.component.value[x] is missing.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( obs-6 )")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why the component result is missing\
Binding: [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html "http://hl7.org/fhir/ValueSet/data-absent-reason") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes specifying why the result (Observation.value\[x\]) is missing.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Observation.component.[interpretation](StructureDefinition-openelis-observation-definitions.html#Observation.component.interpretation "A categorical assessment of an observation value.  For example, high, low, normal.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

High, low, normal, etc.\
Binding: [ObservationInterpretationCodes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html "http://hl7.org/fhir/ValueSet/observation-interpretation") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes identifying interpretations of observations.\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_resource.png "Resource") Observation.component.[referenceRange](StructureDefinition-openelis-observation-definitions.html#Observation.component.referenceRange "Guidance on how to interpret the value by comparison to a normal or recommended range.")

0..\*

See [referenceRange (Observation)](http://hl7.org/fhir/R4/observation.html#Observation.referenceRange "Observation.referenceRange")

Provides guide for interpretation of component result\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Observation.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:resultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:resultUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [ObservationStatus](http://hl7.org/fhir/R4/valueset-observation-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.category | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Observation Category Codes](http://hl7.org/fhir/R4/valueset-observation-category.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.value\[x\]:valueQuantity.​comparator | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [QuantityComparator](http://hl7.org/fhir/R4/valueset-quantity-comparator.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.dataAbsentReason | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.interpretation | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [Observation Interpretation Codes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Observation Methods](http://hl7.org/fhir/R4/valueset-observation-methods.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.referenceRange.​type | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Observation Reference Range Meaning Codes](http://hl7.org/fhir/R4/valueset-referencerange-meaning.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.referenceRange.​appliesTo | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Observation Reference Range Applies To Codes](http://hl7.org/fhir/R4/valueset-referencerange-appliesto.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [LOINC Codes](http://hl7.org/fhir/R4/valueset-observation-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​dataAbsentReason | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [DataAbsentReason](http://hl7.org/fhir/R4/valueset-data-absent-reason.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Observation.component.​interpretation | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [Observation Interpretation Codes](http://hl7.org/fhir/R4/valueset-observation-interpretation.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Observation](http://hl7.org/fhir/R4/observation.html)

**Summary**

Mandatory: 5 elements(2 nested mandatory elements)\
Must-Support: 16 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)
- [OpenELIS Analyzer Device (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-analyzer-device)](StructureDefinition-openelis-analyzer-device.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Observation.identifier
- The element 1 is sliced based on the value of Observation.value\[x\]

 

Other representations of profile: [CSV](../StructureDefinition-openelis-observation.csv), [Excel](../StructureDefinition-openelis-observation.xlsx), [Schematron](../StructureDefinition-openelis-observation.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
