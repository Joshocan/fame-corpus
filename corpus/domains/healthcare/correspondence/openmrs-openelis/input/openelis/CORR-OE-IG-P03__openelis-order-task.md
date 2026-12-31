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
- **OpenELIS Order Task**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-order-task-definitions.html)
- [Mappings](StructureDefinition-openelis-order-task-mappings.html)
- [Examples](StructureDefinition-openelis-order-task-examples.html)
- [XML](StructureDefinition-openelis-order-task.profile.xml.html)
- [JSON](StructureDefinition-openelis-order-task.profile.json.html)
- [TTL](StructureDefinition-openelis-order-task.profile.ttl.html)

## Resource Profile: OpenELIS Order Task

[TABLE]

The Task OpenELIS writes for each order (Sample) to track its state (TaskTransformServiceImpl). When the order came from an EMR Task, partOf points at that Task. When the order is finished, one output per test references its DiagnosticReport.

**Usages:**

- Examples for this Profile: [Task/ed860000-5fab-5072-a257-83bbe38c27f4](Task-ed860000-5fab-5072-a257-83bbe38c27f4.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-order-task.json)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task "A task to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed\
Constraints: inv-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[implicitRules](StructureDefinition-openelis-order-task-definitions.html#Task.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier "The business identifier for this task.")

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn "BasedOn refers to a higher-level authorization that triggered the creation of the task.  It references a "request" resource such as a ServiceRequest, MedicationRequest, ServiceRequest, CarePlan, etc. which is distinct from the "request" resource the task is seeking to fulfill.  This latter resource is referenced by FocusOn.  For example, based on a ServiceRequest (= BasedOn), a task is created to fulfill a procedureRequest ( = FocusOn ) to collect a specimen from a patient.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf "Task that this particular task is part of.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status "The current status of the task.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +\
Binding: [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html "http://hl7.org/fhir/ValueSet/task-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The current status of the task.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent "Indicates the "level" of actionability associated with the Task, i.e. i+R[9]Cs this a proposed task, a planned task, an actionable task, etc.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html "http://hl7.org/fhir/ValueSet/task-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Distinguishes whether the task is a proposal, plan or full order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority "Indicates how quickly the Task should be addressed with respect to other requests.")

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The task's priority.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for "The entity who benefits from the performance of the service specified in the task (e.g., the patient).")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn "The date and time this task was created.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output "Outputs produced by the Task.")

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.output.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.output.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type "The name of the Output parameter.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Identified issues", "Preliminary results", "Filler order", "Final results", etc.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D "The value of the Output parameter as a basic type.")

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Task.identifier:orderUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.output.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Task](http://hl7.org/fhir/R4/task.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task)

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier)

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn)

S This element must be supported.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority)

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn)

S This element must be supported.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_element.gif "Element") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output)

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type)

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_element.gif "Element") Task.output.type.[coding](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.output.type.coding.[system](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.system)

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/task_output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Task.output.type.coding.[code](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.code)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Required Pattern: DiagnosticReport

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D)

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task "A task to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed\
Constraints: inv-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[meta](StructureDefinition-openelis-order-task-definitions.html#Task.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[implicitRules](StructureDefinition-openelis-order-task-definitions.html#Task.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[language](StructureDefinition-openelis-order-task-definitions.html#Task.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[text](StructureDefinition-openelis-order-task-definitions.html#Task.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Task.[contained](StructureDefinition-openelis-order-task-definitions.html#Task.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier "The business identifier for this task.")

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[id](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Task.Slices for identifier.identifier:orderUuid.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:orderUuid.[type](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:orderUuid.[period](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Task.Slices for identifier.identifier:orderUuid.[assigner](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[id](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Task.Slices for identifier.identifier:accessionNumber.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:accessionNumber.[type](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:accessionNumber.[period](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Task.Slices for identifier.identifier:accessionNumber.[assigner](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[instantiatesCanonical](StructureDefinition-openelis-order-task-definitions.html#Task.instantiatesCanonical "The URL pointing to a *FHIR*-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this Task.")

Σ This element is included in summaries.

0..1

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html))

Formal definition of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[instantiatesUri](StructureDefinition-openelis-order-task-definitions.html#Task.instantiatesUri "The URL pointing to an *externally* maintained  protocol, guideline, orderset or other definition that is adhered to in whole or in part by this Task.")

Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Formal definition of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn "BasedOn refers to a higher-level authorization that triggered the creation of the task.  It references a "request" resource such as a ServiceRequest, MedicationRequest, ServiceRequest, CarePlan, etc. which is distinct from the "request" resource the task is seeking to fulfill.  This latter resource is referenced by FocusOn.  For example, based on a ServiceRequest (= BasedOn), a task is created to fulfill a procedureRequest ( = FocusOn ) to collect a specimen from a patient.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[groupIdentifier](StructureDefinition-openelis-order-task-definitions.html#Task.groupIdentifier "An identifier that links together multiple tasks and other requests that were created in the same context.")

Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Requisition or grouper id

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf "Task that this particular task is part of.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status "The current status of the task.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +\
Binding: [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html "http://hl7.org/fhir/ValueSet/task-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The current status of the task.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[statusReason](StructureDefinition-openelis-order-task-definitions.html#Task.statusReason "An explanation as to why this task is held, failed, was refused, etc.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reason for current status\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify the reason for current status. These will typically be specific to a particular workflow.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[businessStatus](StructureDefinition-openelis-order-task-definitions.html#Task.businessStatus "Contains business-specific nuances of the business state.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

E.g. "Specimen collected", "IV prepped"\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The domain-specific business-contextual sub-state of the task. For example: "Blood drawn", "IV inserted", "Awaiting physician signature", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent "Indicates the "level" of actionability associated with the Task, i.e. i+R[9]Cs this a proposed task, a planned task, an actionable task, etc.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html "http://hl7.org/fhir/ValueSet/task-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Distinguishes whether the task is a proposal, plan or full order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority "Indicates how quickly the Task should be addressed with respect to other requests.")

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The task's priority.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[code](StructureDefinition-openelis-order-task-definitions.html#Task.code "A name or code (or both) briefly describing what the task involves.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Task Type\
Binding: [TaskCode](http://hl7.org/fhir/R4/valueset-task-code.html "http://hl7.org/fhir/ValueSet/task-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify what the task involves. These will typically be specific to a particular workflow.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[description](StructureDefinition-openelis-order-task-definitions.html#Task.description "A free-text description of what is to be performed.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Human-readable explanation of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[focus](StructureDefinition-openelis-order-task-definitions.html#Task.focus "The request being actioned or the resource being manipulated by this task.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

What task is acting on

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for "The entity who benefits from the performance of the service specified in the task (e.g., the patient).")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[encounter](StructureDefinition-openelis-order-task-definitions.html#Task.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) during which this task was created.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Healthcare event during which this task originated

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[executionPeriod](StructureDefinition-openelis-order-task-definitions.html#Task.executionPeriod "Identifies the time action was first taken against the task (start) and/or the time final action was taken against the task prior to marking it as completed (end).")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Start and end time of execution

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn "The date and time this task was created.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[lastModified](StructureDefinition-openelis-order-task-definitions.html#Task.lastModified "The date and time of last modification to this task.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Last Modified Date

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[requester](StructureDefinition-openelis-order-task-definitions.html#Task.requester "The creator of the task.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Device](http://hl7.org/fhir/R4/device.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is asking for task to be done

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[performerType](StructureDefinition-openelis-order-task-definitions.html#Task.performerType "The kind of participant that should perform the task.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested performer\
Binding: [ProcedurePerformerRoleCodes](http://hl7.org/fhir/R4/valueset-performer-role.html "http://hl7.org/fhir/ValueSet/performer-role") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): The type(s) of task performers allowed.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[owner](StructureDefinition-openelis-order-task-definitions.html#Task.owner "Individual organization or Device currently responsible for task execution.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Responsible individual

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[location](StructureDefinition-openelis-order-task-definitions.html#Task.location "Principal physical location where the this task is performed.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Location](http://hl7.org/fhir/R4/location.html))

Where task occurs

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[reasonCode](StructureDefinition-openelis-order-task-definitions.html#Task.reasonCode "A description or code indicating why this task needs to be performed.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why task is needed\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates why the task is needed. E.g. Suspended because patient admitted to hospital.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[reasonReference](StructureDefinition-openelis-order-task-definitions.html#Task.reasonReference "A resource reference indicating why this task needs to be performed.")

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Why task is needed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[insurance](StructureDefinition-openelis-order-task-definitions.html#Task.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be relevant to the Task.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[note](StructureDefinition-openelis-order-task-definitions.html#Task.note "Free-text information captured about the task as it progresses.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments made about the task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[relevantHistory](StructureDefinition-openelis-order-task-definitions.html#Task.relevantHistory "Links to Provenance records for past versions of this Task that identify key state transitions or updates that are likely to be relevant to a user looking at the current version of the task.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Provenance](http://hl7.org/fhir/R4/provenance.html))

Key events in history of the Task\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.[restriction](StructureDefinition-openelis-order-task-definitions.html#Task.restriction "If the Task.focus is a request resource and the task is seeking fulfillment (i.e. is asking for the request to be actioned), this element identifies any limitations on what parts of the referenced request should be actioned.")

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Constraints on fulfillment tasks

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.restriction.[id](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.restriction.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.restriction.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.restriction.[repetitions](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.repetitions "Indicates the number of times the requested action should occur.")

0..1

[positiveInt](http://hl7.org/fhir/R4/datatypes.html#positiveInt)

How many times to repeat

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.restriction.[period](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.period "Over what time-period is fulfillment sought.")

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

When fulfillment sought

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.restriction.[recipient](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.recipient "For requests that are targeted to more than on potential recipient/target, for whom is fulfillment sought?")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Organization](http://hl7.org/fhir/R4/organization.html))

For whom is fulfillment sought?\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.[input](StructureDefinition-openelis-order-task-definitions.html#Task.input "Additional information that may be needed in the execution of the task.")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Information used to perform task\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.[id](StructureDefinition-openelis-order-task-definitions.html#Task.input.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.input.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.input.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.input.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.input.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.[type](StructureDefinition-openelis-order-task-definitions.html#Task.input.type "A code or description indicating how the input is intended to be used as part of the task execution.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for the input\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Comparison source", "Applicable consent", "Concomitent Medications", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Task.input.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.input.value%5Bx%5D "The value of the input parameter as a basic type.")

1..1

Content to use in performing the task

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueBase64Binary

[base64Binary](http://hl7.org/fhir/R4/datatypes.html#base64Binary)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.input.value\[x\].valueCanonical

[canonical](http://hl7.org/fhir/R4/datatypes.html#canonical)(Any)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueCode

[code](http://hl7.org/fhir/R4/datatypes.html#code)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDate

[date](http://hl7.org/fhir/R4/datatypes.html#date)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDecimal

[decimal](http://hl7.org/fhir/R4/datatypes.html#decimal)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueId

[id](http://hl7.org/fhir/R4/datatypes.html#id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueInstant

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueInteger

[integer](http://hl7.org/fhir/R4/datatypes.html#integer)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueMarkdown

[markdown](http://hl7.org/fhir/R4/datatypes.html#markdown)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueOid

[oid](http://hl7.org/fhir/R4/datatypes.html#oid)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valuePositiveInt

[positiveInt](http://hl7.org/fhir/R4/datatypes.html#positiveInt)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueTime

[time](http://hl7.org/fhir/R4/datatypes.html#time)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUnsignedInt

[unsignedInt](http://hl7.org/fhir/R4/datatypes.html#unsignedInt)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUri

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUrl

[url](http://hl7.org/fhir/R4/datatypes.html#url)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUuid

[uuid](http://hl7.org/fhir/R4/datatypes.html#uuid)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAddress

[Address](http://hl7.org/fhir/R4/datatypes.html#Address)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAge

[Age](http://hl7.org/fhir/R4/datatypes.html#Age)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAnnotation

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAttachment

[Attachment](http://hl7.org/fhir/R4/datatypes.html#Attachment)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCoding

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContactPoint

[ContactPoint](http://hl7.org/fhir/R4/datatypes.html#ContactPoint)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCount

[Count](http://hl7.org/fhir/R4/datatypes.html#Count)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDistance

[Distance](http://hl7.org/fhir/R4/datatypes.html#Distance)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDuration

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueHumanName

[HumanName](http://hl7.org/fhir/R4/datatypes.html#HumanName)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueIdentifier

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueMoney

[Money](http://hl7.org/fhir/R4/datatypes.html#Money)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valuePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.input.value\[x\].valueReference

[Reference](http://hl7.org/fhir/R4/references.html#Reference)(Any)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueSampledData

[SampledData](http://hl7.org/fhir/R4/datatypes.html#SampledData)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueSignature

[Signature](http://hl7.org/fhir/R4/datatypes.html#Signature)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContactDetail

[ContactDetail](http://hl7.org/fhir/R4/metadatatypes.html#ContactDetail)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContributor

[Contributor](http://hl7.org/fhir/R4/metadatatypes.html#Contributor)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDataRequirement

[DataRequirement](http://hl7.org/fhir/R4/metadatatypes.html#DataRequirement)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueExpression

[Expression](http://hl7.org/fhir/R4/datatypes.html#Expression)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueParameterDefinition

[ParameterDefinition](http://hl7.org/fhir/R4/metadatatypes.html#ParameterDefinition)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRelatedArtifact

[RelatedArtifact](http://hl7.org/fhir/R4/metadatatypes.html#RelatedArtifact)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueTriggerDefinition

[TriggerDefinition](http://hl7.org/fhir/R4/metadatatypes.html#TriggerDefinition)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueUsageContext

[UsageContext](http://hl7.org/fhir/R4/metadatatypes.html#UsageContext)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDosage

[Dosage](http://hl7.org/fhir/R4/datatypes.html#Dosage)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueMeta

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output "Outputs produced by the Task.")

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.output.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.output.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type "The name of the Output parameter.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Identified issues", "Preliminary results", "Filler order", "Final results", etc.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.type.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.output.type.[coding](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding "A reference to a code defined by a terminology system.")

Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.type.coding.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[system](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/task_output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[version](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[code](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Required Pattern: DiagnosticReport

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[display](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[userSelected](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.[text](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D "The value of the Output parameter as a basic type.")

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Task.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:orderUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:orderUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.statusReason | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.businessStatus | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Task Codes](http://hl7.org/fhir/R4/valueset-task-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.performerType | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Procedure Performer Role Codes](http://hl7.org/fhir/R4/valueset-performer-role.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.reasonCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.input.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.output.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Task](http://hl7.org/fhir/R4/task.html)

**Summary**

Mandatory: 8 elements\
Must-Support: 11 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS DiagnosticReport (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-diagnostic-report)](StructureDefinition-openelis-diagnostic-report.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Task.identifier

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task "A task to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed\
Constraints: inv-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[implicitRules](StructureDefinition-openelis-order-task-definitions.html#Task.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier "The business identifier for this task.")

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn "BasedOn refers to a higher-level authorization that triggered the creation of the task.  It references a "request" resource such as a ServiceRequest, MedicationRequest, ServiceRequest, CarePlan, etc. which is distinct from the "request" resource the task is seeking to fulfill.  This latter resource is referenced by FocusOn.  For example, based on a ServiceRequest (= BasedOn), a task is created to fulfill a procedureRequest ( = FocusOn ) to collect a specimen from a patient.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf "Task that this particular task is part of.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status "The current status of the task.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +\
Binding: [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html "http://hl7.org/fhir/ValueSet/task-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The current status of the task.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent "Indicates the "level" of actionability associated with the Task, i.e. i+R[9]Cs this a proposed task, a planned task, an actionable task, etc.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html "http://hl7.org/fhir/ValueSet/task-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Distinguishes whether the task is a proposal, plan or full order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority "Indicates how quickly the Task should be addressed with respect to other requests.")

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The task's priority.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for "The entity who benefits from the performance of the service specified in the task (e.g., the patient).")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn "The date and time this task was created.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output "Outputs produced by the Task.")

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.output.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.output.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type "The name of the Output parameter.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Identified issues", "Preliminary results", "Filler order", "Final results", etc.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D "The value of the Output parameter as a basic type.")

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Task.identifier:orderUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.output.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

**Differential View**

This structure is derived from [Task](http://hl7.org/fhir/R4/task.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task)

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier)

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn)

S This element must be supported.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority)

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn)

S This element must be supported.

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_element.gif "Element") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output)

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type)

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_element.gif "Element") Task.output.type.[coding](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding)

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Task.output.type.coding.[system](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.system)

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/task_output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Task.output.type.coding.[code](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.code)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Required Pattern: DiagnosticReport

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D)

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Task](StructureDefinition-openelis-order-task-definitions.html#Task "A task to be performed.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..\*

[Task](http://hl7.org/fhir/R4/task.html)

A task to be performed\
Constraints: inv-1\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[id](StructureDefinition-openelis-order-task-definitions.html#Task.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[meta](StructureDefinition-openelis-order-task-definitions.html#Task.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[implicitRules](StructureDefinition-openelis-order-task-definitions.html#Task.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[language](StructureDefinition-openelis-order-task-definitions.html#Task.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[text](StructureDefinition-openelis-order-task-definitions.html#Task.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Task.[contained](StructureDefinition-openelis-order-task-definitions.html#Task.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Task.[Slices for identifier](StructureDefinition-openelis-order-task-definitions.html#Task.identifier "The business identifier for this task.")

S This element must be supported.

2..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Task Instance Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:orderUuid](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid "Slice orderUuid: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS order (Sample) UUID (equals Task.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[id](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Task.Slices for identifier.identifier:orderUuid.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:orderUuid.[type](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:orderUuid.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:orderUuid.[period](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Task.Slices for identifier.identifier:orderUuid.[assigner](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:orderUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Task.Slices for identifier.[identifier:accessionNumber](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber "Slice accessionNumber: The business identifier for this task.")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab (accession) number\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[id](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Task.Slices for identifier.identifier:accessionNumber.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[use](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:accessionNumber.[type](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[system](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/order_accessionNumber

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Task.Slices for identifier.identifier:accessionNumber.[value](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Task.Slices for identifier.identifier:accessionNumber.[period](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Task.Slices for identifier.identifier:accessionNumber.[assigner](StructureDefinition-openelis-order-task-definitions.html#Task.identifier:accessionNumber.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[instantiatesCanonical](StructureDefinition-openelis-order-task-definitions.html#Task.instantiatesCanonical "The URL pointing to a *FHIR*-defined protocol, guideline, orderset or other definition that is adhered to in whole or in part by this Task.")

Σ This element is included in summaries.

0..1

[canonical](http://hl7.org/fhir/R4/references.html)([ActivityDefinition](http://hl7.org/fhir/R4/activitydefinition.html))

Formal definition of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[instantiatesUri](StructureDefinition-openelis-order-task-definitions.html#Task.instantiatesUri "The URL pointing to an *externally* maintained  protocol, guideline, orderset or other definition that is adhered to in whole or in part by this Task.")

Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Formal definition of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[basedOn](StructureDefinition-openelis-order-task-definitions.html#Task.basedOn "BasedOn refers to a higher-level authorization that triggered the creation of the task.  It references a "request" resource such as a ServiceRequest, MedicationRequest, ServiceRequest, CarePlan, etc. which is distinct from the "request" resource the task is seeking to fulfill.  This latter resource is referenced by FocusOn.  For example, based on a ServiceRequest (= BasedOn), a task is created to fulfill a procedureRequest ( = FocusOn ) to collect a specimen from a patient.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Request fulfilled by this task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[groupIdentifier](StructureDefinition-openelis-order-task-definitions.html#Task.groupIdentifier "An identifier that links together multiple tasks and other requests that were created in the same context.")

Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Requisition or grouper id

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[partOf](StructureDefinition-openelis-order-task-definitions.html#Task.partOf "Task that this particular task is part of.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Task](http://hl7.org/fhir/R4/task.html))

The EMR Task the order was received from\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[status](StructureDefinition-openelis-order-task-definitions.html#Task.status "The current status of the task.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

draft \| requested \| received \| accepted \| +\
Binding: [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html "http://hl7.org/fhir/ValueSet/task-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The current status of the task.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[statusReason](StructureDefinition-openelis-order-task-definitions.html#Task.statusReason "An explanation as to why this task is held, failed, was refused, etc.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Reason for current status\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify the reason for current status. These will typically be specific to a particular workflow.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[businessStatus](StructureDefinition-openelis-order-task-definitions.html#Task.businessStatus "Contains business-specific nuances of the business state.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

E.g. "Specimen collected", "IV prepped"\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The domain-specific business-contextual sub-state of the task. For example: "Blood drawn", "IV inserted", "Awaiting physician signature", etc.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[intent](StructureDefinition-openelis-order-task-definitions.html#Task.intent "Indicates the "level" of actionability associated with the Task, i.e. i+R[9]Cs this a proposed task, a planned task, an actionable task, etc.")

S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

unknown \| proposal \| plan \| order \| original-order \| reflex-order \| filler-order \| instance-order \| option\
Binding: [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html "http://hl7.org/fhir/ValueSet/task-intent") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Distinguishes whether the task is a proposal, plan or full order.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[priority](StructureDefinition-openelis-order-task-definitions.html#Task.priority "Indicates how quickly the Task should be addressed with respect to other requests.")

S This element must be supported.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

routine \| urgent \| asap \| stat\
Binding: [RequestPriority](http://hl7.org/fhir/R4/valueset-request-priority.html "http://hl7.org/fhir/ValueSet/request-priority") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): The task's priority.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[code](StructureDefinition-openelis-order-task-definitions.html#Task.code "A name or code (or both) briefly describing what the task involves.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Task Type\
Binding: [TaskCode](http://hl7.org/fhir/R4/valueset-task-code.html "http://hl7.org/fhir/ValueSet/task-code") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify what the task involves. These will typically be specific to a particular workflow.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[description](StructureDefinition-openelis-order-task-definitions.html#Task.description "A free-text description of what is to be performed.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Human-readable explanation of task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[focus](StructureDefinition-openelis-order-task-definitions.html#Task.focus "The request being actioned or the resource being manipulated by this task.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

What task is acting on

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[for](StructureDefinition-openelis-order-task-definitions.html#Task.for "The entity who benefits from the performance of the service specified in the task (e.g., the patient).")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Beneficiary of the Task

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[encounter](StructureDefinition-openelis-order-task-definitions.html#Task.encounter "The healthcare event  (e.g. a patient and healthcare provider interaction) during which this task was created.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Encounter](http://hl7.org/fhir/R4/encounter.html))

Healthcare event during which this task originated

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[executionPeriod](StructureDefinition-openelis-order-task-definitions.html#Task.executionPeriod "Identifies the time action was first taken against the task (start) and/or the time final action was taken against the task prior to marking it as completed (end).")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Start and end time of execution

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[authoredOn](StructureDefinition-openelis-order-task-definitions.html#Task.authoredOn "The date and time this task was created.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

1..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Creation Date

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.[lastModified](StructureDefinition-openelis-order-task-definitions.html#Task.lastModified "The date and time of last modification to this task.")

Σ This element is included in summaries. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( inv-1 )")

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Task Last Modified Date

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[requester](StructureDefinition-openelis-order-task-definitions.html#Task.requester "The creator of the task.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Device](http://hl7.org/fhir/R4/device.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Who is asking for task to be done

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[performerType](StructureDefinition-openelis-order-task-definitions.html#Task.performerType "The kind of participant that should perform the task.")

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Requested performer\
Binding: [ProcedurePerformerRoleCodes](http://hl7.org/fhir/R4/valueset-performer-role.html "http://hl7.org/fhir/ValueSet/performer-role") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): The type(s) of task performers allowed.\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[owner](StructureDefinition-openelis-order-task-definitions.html#Task.owner "Individual organization or Device currently responsible for task execution.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [Organization](http://hl7.org/fhir/R4/organization.html) \| [CareTeam](http://hl7.org/fhir/R4/careteam.html) \| [HealthcareService](http://hl7.org/fhir/R4/healthcareservice.html) \| [Patient](http://hl7.org/fhir/R4/patient.html) \| [Device](http://hl7.org/fhir/R4/device.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html))

Responsible individual

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[location](StructureDefinition-openelis-order-task-definitions.html#Task.location "Principal physical location where the this task is performed.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Location](http://hl7.org/fhir/R4/location.html))

Where task occurs

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[reasonCode](StructureDefinition-openelis-order-task-definitions.html#Task.reasonCode "A description or code indicating why this task needs to be performed.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Why task is needed\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Indicates why the task is needed. E.g. Suspended because patient admitted to hospital.

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[reasonReference](StructureDefinition-openelis-order-task-definitions.html#Task.reasonReference "A resource reference indicating why this task needs to be performed.")

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Resource](http://hl7.org/fhir/R4/resource.html))

Why task is needed

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[insurance](StructureDefinition-openelis-order-task-definitions.html#Task.insurance "Insurance plans, coverage extensions, pre-authorizations and/or pre-determinations that may be relevant to the Task.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Coverage](http://hl7.org/fhir/R4/coverage.html) \| [ClaimResponse](http://hl7.org/fhir/R4/claimresponse.html))

Associated insurance coverage\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.[note](StructureDefinition-openelis-order-task-definitions.html#Task.note "Free-text information captured about the task as it progresses.")

0..\*

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

Comments made about the task\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.[relevantHistory](StructureDefinition-openelis-order-task-definitions.html#Task.relevantHistory "Links to Provenance records for past versions of this Task that identify key state transitions or updates that are likely to be relevant to a user looking at the current version of the task.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Provenance](http://hl7.org/fhir/R4/provenance.html))

Key events in history of the Task\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.[restriction](StructureDefinition-openelis-order-task-definitions.html#Task.restriction "If the Task.focus is a request resource and the task is seeking fulfillment (i.e. is asking for the request to be actioned), this element identifies any limitations on what parts of the referenced request should be actioned.")

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Constraints on fulfillment tasks

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.restriction.[id](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.restriction.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.restriction.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.restriction.[repetitions](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.repetitions "Indicates the number of times the requested action should occur.")

0..1

[positiveInt](http://hl7.org/fhir/R4/datatypes.html#positiveInt)

How many times to repeat

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.restriction.[period](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.period "Over what time-period is fulfillment sought.")

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

When fulfillment sought

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.restriction.[recipient](StructureDefinition-openelis-order-task-definitions.html#Task.restriction.recipient "For requests that are targeted to more than on potential recipient/target, for whom is fulfillment sought?")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Patient](http://hl7.org/fhir/R4/patient.html) \| [Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html) \| [RelatedPerson](http://hl7.org/fhir/R4/relatedperson.html) \| [Group](http://hl7.org/fhir/R4/group.html) \| [Organization](http://hl7.org/fhir/R4/organization.html))

For whom is fulfillment sought?\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.[input](StructureDefinition-openelis-order-task-definitions.html#Task.input "Additional information that may be needed in the execution of the task.")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Information used to perform task\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.[id](StructureDefinition-openelis-order-task-definitions.html#Task.input.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.input.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.input.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.input.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.input.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.[type](StructureDefinition-openelis-order-task-definitions.html#Task.input.type "A code or description indicating how the input is intended to be used as part of the task execution.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for the input\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Comparison source", "Applicable consent", "Concomitent Medications", etc.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Task.input.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.input.value%5Bx%5D "The value of the input parameter as a basic type.")

1..1

Content to use in performing the task

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueBase64Binary

[base64Binary](http://hl7.org/fhir/R4/datatypes.html#base64Binary)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueBoolean

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.input.value\[x\].valueCanonical

[canonical](http://hl7.org/fhir/R4/datatypes.html#canonical)(Any)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueCode

[code](http://hl7.org/fhir/R4/datatypes.html#code)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDate

[date](http://hl7.org/fhir/R4/datatypes.html#date)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueDecimal

[decimal](http://hl7.org/fhir/R4/datatypes.html#decimal)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueId

[id](http://hl7.org/fhir/R4/datatypes.html#id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueInstant

[instant](http://hl7.org/fhir/R4/datatypes.html#instant)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueInteger

[integer](http://hl7.org/fhir/R4/datatypes.html#integer)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueMarkdown

[markdown](http://hl7.org/fhir/R4/datatypes.html#markdown)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueOid

[oid](http://hl7.org/fhir/R4/datatypes.html#oid)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valuePositiveInt

[positiveInt](http://hl7.org/fhir/R4/datatypes.html#positiveInt)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueString

[string](http://hl7.org/fhir/R4/datatypes.html#string)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueTime

[time](http://hl7.org/fhir/R4/datatypes.html#time)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUnsignedInt

[unsignedInt](http://hl7.org/fhir/R4/datatypes.html#unsignedInt)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUri

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUrl

[url](http://hl7.org/fhir/R4/datatypes.html#url)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.input.value\[x\].valueUuid

[uuid](http://hl7.org/fhir/R4/datatypes.html#uuid)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAddress

[Address](http://hl7.org/fhir/R4/datatypes.html#Address)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAge

[Age](http://hl7.org/fhir/R4/datatypes.html#Age)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAnnotation

[Annotation](http://hl7.org/fhir/R4/datatypes.html#Annotation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueAttachment

[Attachment](http://hl7.org/fhir/R4/datatypes.html#Attachment)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCoding

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContactPoint

[ContactPoint](http://hl7.org/fhir/R4/datatypes.html#ContactPoint)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueCount

[Count](http://hl7.org/fhir/R4/datatypes.html#Count)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDistance

[Distance](http://hl7.org/fhir/R4/datatypes.html#Distance)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDuration

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueHumanName

[HumanName](http://hl7.org/fhir/R4/datatypes.html#HumanName)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueIdentifier

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueMoney

[Money](http://hl7.org/fhir/R4/datatypes.html#Money)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valuePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueQuantity

[Quantity](http://hl7.org/fhir/R4/datatypes.html#Quantity)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRange

[Range](http://hl7.org/fhir/R4/datatypes.html#Range)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRatio

[Ratio](http://hl7.org/fhir/R4/datatypes.html#Ratio)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Task.input.value\[x\].valueReference

[Reference](http://hl7.org/fhir/R4/references.html#Reference)(Any)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueSampledData

[SampledData](http://hl7.org/fhir/R4/datatypes.html#SampledData)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueSignature

[Signature](http://hl7.org/fhir/R4/datatypes.html#Signature)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueTiming

[Timing](http://hl7.org/fhir/R4/datatypes.html#Timing)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContactDetail

[ContactDetail](http://hl7.org/fhir/R4/metadatatypes.html#ContactDetail)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueContributor

[Contributor](http://hl7.org/fhir/R4/metadatatypes.html#Contributor)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDataRequirement

[DataRequirement](http://hl7.org/fhir/R4/metadatatypes.html#DataRequirement)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueExpression

[Expression](http://hl7.org/fhir/R4/datatypes.html#Expression)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueParameterDefinition

[ParameterDefinition](http://hl7.org/fhir/R4/metadatatypes.html#ParameterDefinition)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueRelatedArtifact

[RelatedArtifact](http://hl7.org/fhir/R4/metadatatypes.html#RelatedArtifact)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueTriggerDefinition

[TriggerDefinition](http://hl7.org/fhir/R4/metadatatypes.html#TriggerDefinition)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueUsageContext

[UsageContext](http://hl7.org/fhir/R4/metadatatypes.html#UsageContext)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueDosage

[Dosage](http://hl7.org/fhir/R4/datatypes.html#Dosage)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Task.input.value\[x\].valueMeta

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

![](tbl_spacer.png)![](tbl_vjoin_end-open.png)![](icon_datatype.gif "Data Type") Task.[output](StructureDefinition-openelis-order-task-definitions.html#Task.output "Outputs produced by the Task.")

S This element must be supported.

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

One per test, once the order is finished\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Task.output.[modifierExtension](StructureDefinition-openelis-order-task-definitions.html#Task.output.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.output.[type](StructureDefinition-openelis-order-task-definitions.html#Task.output.type "The name of the Output parameter.")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Label for output\
Binding Description: ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes to identify types of input parameters. These will typically be specific to a particular workflow. E.g. "Identified issues", "Preliminary results", "Filler order", "Final results", etc.

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.type.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Task.output.type.[coding](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding "A reference to a code defined by a terminology system.")

Σ This element is included in summaries.

0..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[id](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Task.output.type.coding.[extension](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[system](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/task_output

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[version](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[code](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Required Pattern: DiagnosticReport

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[display](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.coding.[userSelected](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.coding.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Task.output.type.[text](StructureDefinition-openelis-order-task-definitions.html#Task.output.type.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Task.output.[value\[x\]](StructureDefinition-openelis-order-task-definitions.html#Task.output.value%5Bx%5D "The value of the Output parameter as a basic type.")

1..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html))

Result of output

\
[![doco](https://hl7.org/fhir/R4/help16.png) Documentation for this format](https://build.fhir.org/ig/FHIR/ig-guidance/readingIgs.html#table-views "Legend for this format")

#### Terminology Bindings

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| **Path** | **Status** | **Usage** | **ValueSet** | **Version** | **Source** |
| Task.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:orderUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:orderUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.identifier:accessionNumber.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskStatus](http://hl7.org/fhir/R4/valueset-task-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.statusReason | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.businessStatus | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.intent | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [TaskIntent](http://hl7.org/fhir/R4/valueset-task-intent.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.priority | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [Request priority](http://hl7.org/fhir/R4/valueset-request-priority.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.code | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Task Codes](http://hl7.org/fhir/R4/valueset-task-code.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.performerType | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Procedure Performer Role Codes](http://hl7.org/fhir/R4/valueset-performer-role.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Task.reasonCode | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.input.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |
| Task.output.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) |  | Not State | Unknown |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Task](http://hl7.org/fhir/R4/task.html)

**Summary**

Mandatory: 8 elements\
Must-Support: 11 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS DiagnosticReport (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-diagnostic-report)](StructureDefinition-openelis-diagnostic-report.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Task.identifier

 

Other representations of profile: [CSV](../StructureDefinition-openelis-order-task.csv), [Excel](../StructureDefinition-openelis-order-task.xlsx), [Schematron](../StructureDefinition-openelis-order-task.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
