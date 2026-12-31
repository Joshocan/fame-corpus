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
- **OpenELIS DiagnosticReport**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-diagnostic-report-definitions.html)
- [Mappings](StructureDefinition-openelis-diagnostic-report-mappings.html)
- [Examples](StructureDefinition-openelis-diagnostic-report-examples.html)
- [XML](StructureDefinition-openelis-diagnostic-report.profile.xml.html)
- [JSON](StructureDefinition-openelis-diagnostic-report.profile.json.html)
- [TTL](StructureDefinition-openelis-diagnostic-report.profile.ttl.html)

## Resource Profile: OpenELIS DiagnosticReport

[TABLE]

The report for one ordered test, grouping its results (DiagnosticReportTransformServiceImpl), served from /fhir/DiagnosticReport (read, search and delete only). The id is the Analysis UUID, the same as the matching ServiceRequest id.

**Usages:**

- Refer to this Profile: [OpenELIS Order Task](StructureDefinition-openelis-order-task.html) and [OpenELIS Referral Task](StructureDefinition-openelis-referral-task.html)
- Examples for this Profile: [DiagnosticReport/3b2c3407-5430-5878-9c61-c4c9b9c013c4](DiagnosticReport-3b2c3407-5430-5878-9c61-c4c9b9c013c4.html) and [DiagnosticReport/48549f60-c400-5510-97da-2e2497627e81](DiagnosticReport-48549f60-c400-5510-97da-2e2497627e81.html)
- CapabilityStatements using this Profile: [OpenELIS Global FHIR REST server](CapabilityStatement-OpenELISFhirServer.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-diagnostic-report.json)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport "The findings and interpretation of diagnostic  tests performed on patients, groups of patients, devices, and locations, and/or specimens derived from these. The report includes clinical context such as requesting and provider information, and some mix of atomic results, images, textual and coded interpretations, and formatted representation of diagnostic reports.")

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[implicitRules](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier "Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn "Details concerning a service requested.")

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status "The status of the diagnostic report.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +\
Binding: [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html "http://hl7.org/fhir/ValueSet/diagnostic-report-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of the diagnostic report.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code "A code or name that describes this diagnostic report.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report\
Binding: [LOINCDiagnosticReportCodes](http://hl7.org/fhir/R4/valueset-report-codes.html "http://hl7.org/fhir/ValueSet/report-codes") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes that describe Diagnostic Reports.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject "The subject of the report. Usually, but not always, this is a patient. However, diagnostic services also perform analyses on specimens collected from a variety of other sources.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen "Details about the specimens on which this diagnostic report is based.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result "[Observations](http://hl7.org/fhir/R4/observation.html)  that are part of this diagnostic report.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| DiagnosticReport.identifier:analysisResultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.code | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [LOINC Diagnostic Report Codes](http://hl7.org/fhir/R4/valueset-report-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport)

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport "The findings and interpretation of diagnostic  tests performed on patients, groups of patients, devices, and locations, and/or specimens derived from these. The report includes clinical context such as requesting and provider information, and some mix of atomic results, images, textual and coded interpretations, and formatted representation of diagnostic reports.")

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[meta](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[implicitRules](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[language](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[text](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") DiagnosticReport.[contained](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier "Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[type](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[period](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn "Details concerning a service requested.")

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status "The status of the diagnostic report.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +\
Binding: [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html "http://hl7.org/fhir/ValueSet/diagnostic-report-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of the diagnostic report.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[category](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.category "A code that classifies the clinical discipline, department or diagnostic service that created the report (e.g. cardiology, biochemistry, hematology, MRI). This is used for searching, sorting and display purposes.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Service category\
Binding: [DiagnosticServiceSectionCodes](http://hl7.org/fhir/R4/valueset-diagnostic-service-sections.html "http://hl7.org/fhir/ValueSet/diagnostic-service-sections") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for diagnostic service sections.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code "A code or name that describes this diagnostic report.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report\
Binding: [LOINCDiagnosticReportCodes](http://hl7.org/fhir/R4/valueset-report-codes.html "http://hl7.org/fhir/ValueSet/report-codes") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes that describe Diagnostic Reports.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject "The subject of the report. Usually, but not always, this is a patient. However, diagnostic services also perform analyses on specimens collected from a variety of other sources.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[encounter](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) which this DiagnosticReport is about.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Health care event when test ordered

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") DiagnosticReport.[effective\[x\]](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.effective%5Bx%5D "The time or time-period the observed values are related to. When the subject of the report is a patient, this is usually either the time of the procedure or of specimen collection(s), but very often the source of the date/time is not known, only the date/time itself.")

Σ This element is included in summaries.

0..1

Clinically relevant time/time-period for report

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.effective\[x\].effectiveDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") DiagnosticReport.effective\[x\].effectivePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[issued](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.issued "The date and time that this version of the report was made available to providers, typically after the report was reviewed and verified.")

Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

DateTime this version was made

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[performer](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.performer "The diagnostic service that is responsible for issuing the report.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html))

Responsible Diagnostic Service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[resultsInterpreter](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.resultsInterpreter "The practitioner or organization that is responsible for the report's conclusions and interpretations.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html))

Primary result interpreter\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen "Details about the specimens on which this diagnostic report is based.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result "[Observations](http://hl7.org/fhir/R4/observation.html)  that are part of this diagnostic report.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[imagingStudy](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.imagingStudy "One or more links to full details of any imaging performed during the diagnostic investigation. Typically, this is imaging performed by DICOM enabled modalities, but this is not required. A fully enabled PACS viewer can use this information to provide views of the source images.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html))

Reference to full details of imaging associated with the diagnostic report\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[media](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media "A list of key images associated with this report. The images are generally created during the diagnostic process, and may be directly of the patient, or of treated specimens (i.e. slides of interest).")

Σ This element is included in summaries.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Key images associated with this report\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.media.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.media.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.media.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.media.[comment](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.comment "A comment about the image. Typically, this is used to provide an explanation for why the image is included, or to draw the viewer's attention to important features.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Comment about the image (e.g. explanation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.media.[link](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.link "Reference to the image source.")

Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Media](http://hl7.org/fhir/R4/media.html))

Reference to the image source

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[conclusion](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.conclusion "Concise and clinically contextualized summary conclusion (interpretation/impression) of the diagnostic report.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Clinical conclusion (interpretation) of test results

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[conclusionCode](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.conclusionCode "One or more codes that represent the summary conclusion (interpretation/impression) of the diagnostic report.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Codes for the clinical conclusion of test results\
Binding: [SNOMEDCTClinicalFindings](http://hl7.org/fhir/R4/valueset-clinical-findings.html "http://hl7.org/fhir/ValueSet/clinical-findings") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis codes provided as adjuncts to the report.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[presentedForm](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.presentedForm "Rich text representation of the entire result as issued by the diagnostic service. Multiple formats are allowed but they SHALL be semantically equivalent.")

0..\*

[Attachment](http://hl7.org/fhir/R4/datatypes.html#Attachment)

Entire report as issued\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| DiagnosticReport.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:analysisResultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:analysisResultUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Diagnostic Service Section Codes](http://hl7.org/fhir/R4/valueset-diagnostic-service-sections.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.code | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [LOINC Diagnostic Report Codes](http://hl7.org/fhir/R4/valueset-report-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.conclusionCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Clinical Findings](http://hl7.org/fhir/R4/valueset-clinical-findings.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

**Summary**

Mandatory: 5 elements(2 nested mandatory elements)\
Must-Support: 9 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)
- [OpenELIS Observation (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-observation)](StructureDefinition-openelis-observation.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of DiagnosticReport.identifier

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport "The findings and interpretation of diagnostic  tests performed on patients, groups of patients, devices, and locations, and/or specimens derived from these. The report includes clinical context such as requesting and provider information, and some mix of atomic results, images, textual and coded interpretations, and formatted representation of diagnostic reports.")

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[implicitRules](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier "Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn "Details concerning a service requested.")

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status "The status of the diagnostic report.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +\
Binding: [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html "http://hl7.org/fhir/ValueSet/diagnostic-report-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of the diagnostic report.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code "A code or name that describes this diagnostic report.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report\
Binding: [LOINCDiagnosticReportCodes](http://hl7.org/fhir/R4/valueset-report-codes.html "http://hl7.org/fhir/ValueSet/report-codes") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes that describe Diagnostic Reports.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject "The subject of the report. Usually, but not always, this is a patient. However, diagnostic services also perform analyses on specimens collected from a variety of other sources.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen "Details about the specimens on which this diagnostic report is based.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result "[Observations](http://hl7.org/fhir/R4/observation.html)  that are part of this diagnostic report.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| DiagnosticReport.identifier:analysisResultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.code | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [LOINC Diagnostic Report Codes](http://hl7.org/fhir/R4/valueset-report-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

**Differential View**

This structure is derived from [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport)

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn)

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [DiagnosticReport](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport "The findings and interpretation of diagnostic  tests performed on patients, groups of patients, devices, and locations, and/or specimens derived from these. The report includes clinical context such as requesting and provider information, and some mix of atomic results, images, textual and coded interpretations, and formatted representation of diagnostic reports.")

0..\*

[DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

A Diagnostic report - a combination of request information, atomic results, images, interpretation, as well as formatted reports\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[meta](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[implicitRules](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[language](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[text](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") DiagnosticReport.[contained](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") DiagnosticReport.[Slices for identifier](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier "Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Business identifier for report\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:analysisResultUuid](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid "Slice analysisResultUuid: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Analysis UUID (equals DiagnosticReport.id and ServiceRequest.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[type](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/analysisResult_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[period](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:analysisResultUuid.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:analysisResultUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") DiagnosticReport.Slices for identifier.[identifier:facility](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility "Slice facility: Identifiers assigned to this report by the performer or other systems.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") DiagnosticReport.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[basedOn](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.basedOn "Details concerning a service requested.")

S This element must be supported.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

What was requested\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[status](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.status "The status of the diagnostic report.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

registered \| partial \| preliminary \| final +\
Binding: [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html "http://hl7.org/fhir/ValueSet/diagnostic-report-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The status of the diagnostic report.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[category](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.category "A code that classifies the clinical discipline, department or diagnostic service that created the report (e.g. cardiology, biochemistry, hematology, MRI). This is used for searching, sorting and display purposes.")

Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Service category\
Binding: [DiagnosticServiceSectionCodes](http://hl7.org/fhir/R4/valueset-diagnostic-service-sections.html "http://hl7.org/fhir/ValueSet/diagnostic-service-sections") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes for diagnostic service sections.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[code](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.code "A code or name that describes this diagnostic report.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Name/Code for this diagnostic report\
Binding: [LOINCDiagnosticReportCodes](http://hl7.org/fhir/R4/valueset-report-codes.html "http://hl7.org/fhir/ValueSet/report-codes") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): Codes that describe Diagnostic Reports.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[subject](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.subject "The subject of the report. Usually, but not always, this is a patient. However, diagnostic services also perform analyses on specimens collected from a variety of other sources.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

The subject of the report - usually, but not always, the patient

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[encounter](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) which this DiagnosticReport is about.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Health care event when test ordered

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_choice.gif "Choice of Types") DiagnosticReport.[effective\[x\]](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.effective%5Bx%5D "The time or time-period the observed values are related to. When the subject of the report is a patient, this is usually either the time of the procedure or of specimen collection(s), but very often the source of the date/time is not known, only the date/time itself.")

Σ This element is included in summaries.

0..1

Clinically relevant time/time-period for report

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.effective\[x\].effectiveDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") DiagnosticReport.effective\[x\].effectivePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[issued](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.issued "The date and time that this version of the report was made available to providers, typically after the report was reviewed and verified.")

Σ This element is included in summaries.

0..1

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

DateTime this version was made

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[performer](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.performer "The diagnostic service that is responsible for issuing the report.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html))

Responsible Diagnostic Service\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[resultsInterpreter](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.resultsInterpreter "The practitioner or organization that is responsible for the report's conclusions and interpretations.")

Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html))

Primary result interpreter\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[specimen](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.specimen "Details about the specimens on which this diagnostic report is based.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Specimen](StructureDefinition-openelis-specimen.html))

Specimens this report is based on\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[result](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.result "[Observations](http://hl7.org/fhir/R4/observation.html)  that are part of this diagnostic report.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Observation](StructureDefinition-openelis-observation.html))

Every result recorded for the test (one per component)\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.[imagingStudy](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.imagingStudy "One or more links to full details of any imaging performed during the diagnostic investigation. Typically, this is imaging performed by DICOM enabled modalities, but this is not required. A fully enabled PACS viewer can use this information to provide views of the source images.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([ImagingStudy](http://hl7.org/fhir/R4/imagingstudy.html))

Reference to full details of imaging associated with the diagnostic report\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[media](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media "A list of key images associated with this report. The images are generally created during the diagnostic process, and may be directly of the patient, or of treated specimens (i.e. slides of interest).")

Σ This element is included in summaries.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Key images associated with this report\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.media.[id](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") DiagnosticReport.media.[extension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") DiagnosticReport.media.[modifierExtension](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.media.[comment](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.comment "A comment about the image. Typically, this is used to provide an explanation for why the image is included, or to draw the viewer's attention to important features.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Comment about the image (e.g. explanation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") DiagnosticReport.media.[link](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.media.link "Reference to the image source.")

Σ This element is included in summaries.

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([Media](http://hl7.org/fhir/R4/media.html))

Reference to the image source

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") DiagnosticReport.[conclusion](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.conclusion "Concise and clinically contextualized summary conclusion (interpretation/impression) of the diagnostic report.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Clinical conclusion (interpretation) of test results

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[conclusionCode](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.conclusionCode "One or more codes that represent the summary conclusion (interpretation/impression) of the diagnostic report.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Codes for the clinical conclusion of test results\
Binding: [SNOMEDCTClinicalFindings](http://hl7.org/fhir/R4/valueset-clinical-findings.html "http://hl7.org/fhir/ValueSet/clinical-findings") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Diagnosis codes provided as adjuncts to the report.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") DiagnosticReport.[presentedForm](StructureDefinition-openelis-diagnostic-report-definitions.html#DiagnosticReport.presentedForm "Rich text representation of the entire result as issued by the diagnostic service. Multiple formats are allowed but they SHALL be semantically equivalent.")

0..\*

[Attachment](http://hl7.org/fhir/R4/datatypes.html#Attachment)

Entire report as issued\

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| DiagnosticReport.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:analysisResultUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:analysisResultUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [DiagnosticReportStatus](http://hl7.org/fhir/R4/valueset-diagnostic-report-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.category | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Diagnostic Service Section Codes](http://hl7.org/fhir/R4/valueset-diagnostic-service-sections.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.code | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [LOINC Diagnostic Report Codes](http://hl7.org/fhir/R4/valueset-report-codes.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| DiagnosticReport.conclusionCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Clinical Findings](http://hl7.org/fhir/R4/valueset-clinical-findings.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [DiagnosticReport](http://hl7.org/fhir/R4/diagnosticreport.html)

**Summary**

Mandatory: 5 elements(2 nested mandatory elements)\
Must-Support: 9 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS Specimen (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-specimen)](StructureDefinition-openelis-specimen.html)
- [OpenELIS Observation (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-observation)](StructureDefinition-openelis-observation.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of DiagnosticReport.identifier

 

Other representations of profile: [CSV](../StructureDefinition-openelis-diagnostic-report.csv), [Excel](../StructureDefinition-openelis-diagnostic-report.xlsx), [Schematron](../StructureDefinition-openelis-diagnostic-report.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
