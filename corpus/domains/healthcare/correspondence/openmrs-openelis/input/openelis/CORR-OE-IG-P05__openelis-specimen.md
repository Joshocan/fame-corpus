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
- **OpenELIS Specimen**

OpenELIS Global FHIR Implementation Guide - Local Development build (v0.2.2) built by the FHIR (HL7® FHIR® Standard) Build Tools. See the [Directory of published versions](https://digi-uw.github.io/openelis-global2-fhir-ig/history.html)

- [Content](#)
- [Detailed Descriptions](StructureDefinition-openelis-specimen-definitions.html)
- [Mappings](StructureDefinition-openelis-specimen-mappings.html)
- [Examples](StructureDefinition-openelis-specimen-examples.html)
- [XML](StructureDefinition-openelis-specimen.profile.xml.html)
- [JSON](StructureDefinition-openelis-specimen.profile.json.html)
- [TTL](StructureDefinition-openelis-specimen.profile.ttl.html)

## Resource Profile: OpenELIS Specimen

[TABLE]

A sample item as OpenELIS produces it (SpecimenTransformServiceImpl) and serves it from /fhir/Specimen.

**Usages:**

- Refer to this Profile: [OpenELIS DiagnosticReport](StructureDefinition-openelis-diagnostic-report.html), [OpenELIS Observation](StructureDefinition-openelis-observation.html), [OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html) and [Shipped specimen](StructureDefinition-shipment-specimen.html)
- Examples for this Profile: [Specimen/97b37d86-fd55-529b-bbd7-4766f3988fab](Specimen-97b37d86-fd55-529b-bbd7-4766f3988fab.html)
- CapabilityStatements using this Profile: [OpenELIS Global FHIR REST server](CapabilityStatement-OpenELISFhirServer.html)

You can also check for [usages in the FHIR IG Statistics](https://packages2.fhir.org/xig/resource/org.openelisglobal.fhir%7Ccurrent/StructureDefinition/StructureDefinition-openelis-specimen.json)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen "A sample to be used for analysis.")

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[implicitRules](StructureDefinition-openelis-specimen-definitions.html#Specimen.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier "Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier "The identifier assigned by the lab when accessioning specimen(s). This is not necessarily the same as the specimen identifier, depending on local lab procedures.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status "The availability of the specimen.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error\
Binding: [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html "http://hl7.org/fhir/ValueSet/specimen-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status/availability of a specimen.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type "The kind of material that forms the specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen\
Binding: [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html "http://terminology.hl7.org/ValueSet/v2-0487") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The type of the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject "Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime "Time when specimen was received for processing or testing.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request "Details concerning a service request that required a specimen to be collected.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection "Details concerning the specimen collection.")

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension "An Extension")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.collection.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector "Person who collected the specimen.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D "Time when specimen was collected from subject - the physiologically relevant time.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method "A coded value specifying the technique that is used to perform the procedure.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection\
Binding: [FHIRSpecimenCollectionMethod](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html "http://hl7.org/fhir/ValueSet/specimen-collection-method") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The technique that is used to perform the procedure.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite "Anatomical location from which the specimen was collected (if subject is a patient). This is the target site.  This element is not used for environmental specimens.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container "The container holding the specimen.  The recursive nature of containers; i.e. blood in tube in tray in rack is not addressed here.")

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.container.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type "The type of container associated with the specimen (e.g. slide, aliquot, etc.).")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Binding: [SpecimenContainerType](http://hl7.org/fhir/R4/valueset-specimen-container-type.html "http://hl7.org/fhir/ValueSet/specimen-container-type") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type of specimen container.\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.coding.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[version](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.version)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[userSelected](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.userSelected)

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[text](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.text)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity "The quantity of specimen in the container; may be volume, dimensions, or other appropriate measurements, depending on the specimen type.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition "A mode or state of being that describes the nature of the specimen.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen\
Binding: [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html "http://terminology.hl7.org/ValueSet/v2-0493") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the state of the specimen.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note "To communicate any details or issues about the specimen or during the specimen collection. (for example: broken vial, sent with patient, frozen).")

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
| Specimen.identifier:sampleItemUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.collection.​method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [FHIR Specimen Collection Method](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen Container Type](http://hl7.org/fhir/R4/valueset-specimen-container-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.condition | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Specimen](http://hl7.org/fhir/R4/specimen.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen)

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier)

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding)

S This element must be supported.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType")

S This element must be supported.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection)

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method)

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite)

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container)

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type)

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity)

S This element must be supported.

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition)

S This element must be supported.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen "A sample to be used for analysis.")

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[meta](StructureDefinition-openelis-specimen-definitions.html#Specimen.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[implicitRules](StructureDefinition-openelis-specimen-definitions.html#Specimen.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[language](StructureDefinition-openelis-specimen-definitions.html#Specimen.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[text](StructureDefinition-openelis-specimen-definitions.html#Specimen.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Specimen.[contained](StructureDefinition-openelis-specimen-definitions.html#Specimen.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier "Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.Slices for identifier.identifier:sampleItemUuid.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:sampleItemUuid.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier "The identifier assigned by the lab when accessioning specimen(s). This is not necessarily the same as the specimen identifier, depending on local lab procedures.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.accessionIdentifier.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.accessionIdentifier.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.accessionIdentifier.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Specimen.accessionIdentifier.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status "The availability of the specimen.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error\
Binding: [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html "http://hl7.org/fhir/ValueSet/specimen-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status/availability of a specimen.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type "The kind of material that forms the specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen\
Binding: [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html "http://terminology.hl7.org/ValueSet/v2-0487") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The type of the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.type.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.type.Slices for coding.coding:oeSampleType.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[version](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[display](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[userSelected](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.[text](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject "Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime "Time when specimen was received for processing or testing.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[parent](StructureDefinition-openelis-specimen-definitions.html#Specimen.parent "Reference to the parent (source) specimen which is used when the specimen was either derived from or a component of another specimen.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Specimen from which this specimen originated\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request "Details concerning a service request that required a specimen to be collected.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection "Details concerning the specimen collection.")

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension "An Extension")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.collection.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector "Person who collected the specimen.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D "Time when specimen was collected from subject - the physiologically relevant time.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[duration](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.duration "The span of time over which the collection of a specimen occurred.")

Σ This element is included in summaries.

0..1

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

How long it took to collect specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[quantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.quantity "The quantity of specimen collected; for instance the volume of a blood sample, or the physical measurement of an anatomic pathology sample.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

The quantity of specimen collected\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method "A coded value specifying the technique that is used to perform the procedure.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection\
Binding: [FHIRSpecimenCollectionMethod](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html "http://hl7.org/fhir/ValueSet/specimen-collection-method") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The technique that is used to perform the procedure.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite "Anatomical location from which the specimen was collected (if subject is a patient). This is the target site.  This element is not used for environmental specimens.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.collection.[fastingStatus\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.fastingStatus%5Bx%5D "Abstinence or reduction from some or all food, drink, or both, for a period of time prior to sample collection.")

Σ This element is included in summaries.

0..1

Whether or how long patient abstained from food and/or drink\
Binding: [hl7VS-relevantClincialInformation](http://terminology.hl7.org/7.4.0/ValueSet-v2-0916.html "http://terminology.hl7.org/ValueSet/v2-0916") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the fasting status of the patient.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.fastingStatus\[x\].fastingStatusCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.collection.fastingStatus\[x\].fastingStatusDuration

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[processing](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing "Details concerning processing and processing steps for the specimen.")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Processing and processing step details\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.processing.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.processing.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.[description](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.description "Textual description of procedure.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Textual description of procedure

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.processing.[procedure](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.procedure "A coded value specifying the procedure used to process the specimen.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Indicates the treatment step applied to the specimen\
Binding: [SpecimenProcessingProcedure](http://hl7.org/fhir/R4/valueset-specimen-processing-procedure.html "http://hl7.org/fhir/ValueSet/specimen-processing-procedure") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type indicating the technique used to process the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.processing.[additive](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.additive "Material used in the processing step.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Substance](http://hl7.org/fhir/R4/substance.html))

Material used in the processing step\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.processing.[time\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.time%5Bx%5D "A record of the time or period when the specimen processing occurred.  For example the time of sample fixation or the period of time the sample was in formalin.")

0..1

Date and time of specimen processing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.time\[x\].timeDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.processing.time\[x\].timePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container "The container holding the specimen.  The recursive nature of containers; i.e. blood in tube in tray in rack is not addressed here.")

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.container.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.container.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.identifier "Id for container. There may be multiple; a manufacturer's bar code, lab assigned identifier, etc. The container ID may differ from the specimen id in some circumstances.")

Σ This element is included in summaries.

0..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Id for the container\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.[description](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.description "Textual description of the container.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Textual description of the container

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type "The type of container associated with the specimen (e.g. slide, aliquot, etc.).")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Binding: [SpecimenContainerType](http://hl7.org/fhir/R4/valueset-specimen-container-type.html "http://hl7.org/fhir/ValueSet/specimen-container-type") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type of specimen container.\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.coding.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[version](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.version)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[userSelected](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.userSelected)

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[text](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.text)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[capacity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.capacity "The capacity (volume or other measure) the container may contain.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Container volume or size\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity "The quantity of specimen in the container; may be volume, dimensions, or other appropriate measurements, depending on the specimen type.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.container.[additive\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.additive%5Bx%5D "Introduced substance to preserve, maintain or enhance the specimen. Examples: Formalin, Citrate, EDTA.")

0..1

Additive associated with container\
Binding: [hl7VS-additivePreservative](http://terminology.hl7.org/7.4.0/ValueSet-v2-0371.html "http://terminology.hl7.org/ValueSet/v2-0371") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Substance added to specimen container.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.additive\[x\].additiveCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Specimen.container.additive\[x\].additiveReference

[Reference](http://hl7.org/fhir/R4/references.html#Reference)([Substance](http://hl7.org/fhir/R4/substance.html))

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition "A mode or state of being that describes the nature of the specimen.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen\
Binding: [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html "http://terminology.hl7.org/ValueSet/v2-0493") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the state of the specimen.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note "To communicate any details or issues about the specimen or during the specimen collection. (for example: broken vial, sent with patient, frozen).")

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
| Specimen.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:sampleItemUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:sampleItemUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.collection.​method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [FHIR Specimen Collection Method](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​fastingStatus\[x\] | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-relevantClincialInformation](http://terminology.hl7.org/7.4.0/ValueSet-v2-0916.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.processing.​procedure | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen processing procedure](http://hl7.org/fhir/R4/valueset-specimen-processing-procedure.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen Container Type](http://hl7.org/fhir/R4/valueset-specimen-container-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.additive\[x\] | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-additivePreservative](http://terminology.hl7.org/7.4.0/ValueSet-v2-0371.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.condition | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Specimen](http://hl7.org/fhir/R4/specimen.html)

**Summary**

Mandatory: 15 elements(2 nested mandatory elements)\
Must-Support: 20 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)

**Extensions**

This structure refers to these extensions:

- [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Specimen.identifier
- The element 1 is sliced based on the value of Specimen.type.coding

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen "A sample to be used for analysis.")

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[implicitRules](StructureDefinition-openelis-specimen-definitions.html#Specimen.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier "Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier "The identifier assigned by the lab when accessioning specimen(s). This is not necessarily the same as the specimen identifier, depending on local lab procedures.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status "The availability of the specimen.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error\
Binding: [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html "http://hl7.org/fhir/ValueSet/specimen-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status/availability of a specimen.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type "The kind of material that forms the specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen\
Binding: [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html "http://terminology.hl7.org/ValueSet/v2-0487") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The type of the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject "Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime "Time when specimen was received for processing or testing.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request "Details concerning a service request that required a specimen to be collected.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection "Details concerning the specimen collection.")

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension "An Extension")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.collection.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector "Person who collected the specimen.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D "Time when specimen was collected from subject - the physiologically relevant time.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method "A coded value specifying the technique that is used to perform the procedure.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection\
Binding: [FHIRSpecimenCollectionMethod](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html "http://hl7.org/fhir/ValueSet/specimen-collection-method") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The technique that is used to perform the procedure.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite "Anatomical location from which the specimen was collected (if subject is a patient). This is the target site.  This element is not used for environmental specimens.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container "The container holding the specimen.  The recursive nature of containers; i.e. blood in tube in tray in rack is not addressed here.")

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.container.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type "The type of container associated with the specimen (e.g. slide, aliquot, etc.).")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Binding: [SpecimenContainerType](http://hl7.org/fhir/R4/valueset-specimen-container-type.html "http://hl7.org/fhir/ValueSet/specimen-container-type") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type of specimen container.\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.coding.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[version](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.version)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[userSelected](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.userSelected)

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[text](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.text)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity "The quantity of specimen in the container; may be volume, dimensions, or other appropriate measurements, depending on the specimen type.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition "A mode or state of being that describes the nature of the specimen.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen\
Binding: [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html "http://terminology.hl7.org/ValueSet/v2-0493") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the state of the specimen.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note "To communicate any details or issues about the specimen or during the specimen collection. (for example: broken vial, sent with patient, frozen).")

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
| Specimen.identifier:sampleItemUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.collection.​method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [FHIR Specimen Collection Method](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen Container Type](http://hl7.org/fhir/R4/valueset-specimen-container-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.condition | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

**Differential View**

This structure is derived from [Specimen](http://hl7.org/fhir/R4/specimen.html)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen)

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id)

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier)

S This element must be supported.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid")

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility")

S This element must be supported.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use)

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier)

S This element must be supported.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status)

S This element must be supported.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type)

S This element must be supported.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding)

S This element must be supported.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType")

S This element must be supported.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_element.gif "Element") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_element.gif "Element") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject)

S This element must be supported.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request)

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection)

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector)

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D)

S This element must be supported.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method)

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite)

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container)

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_element.gif "Element") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type)

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity)

S This element must be supported.

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_element.gif "Element") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition)

S This element must be supported.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_element.gif "Element") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note)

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

![](tbl_spacer.png)![](icon_resource.png "Resource") [Specimen](StructureDefinition-openelis-specimen-definitions.html#Specimen "A sample to be used for analysis.")

0..\*

[Specimen](http://hl7.org/fhir/R4/specimen.html)

Sample for analysis\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.id "The logical id of the resource, as used in the URL for the resource. Once assigned, this value never changes.")

Σ This element is included in summaries.

0..1

[id](http://hl7.org/fhir/R4/datatypes.html#id)

Logical id of this artifact

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[meta](StructureDefinition-openelis-specimen-definitions.html#Specimen.meta "The metadata about the resource. This is content that is maintained by the infrastructure. Changes to the content might not always be associated with version changes to the resource.")

Σ This element is included in summaries.

0..1

[Meta](http://hl7.org/fhir/R4/datatypes.html#Meta)

Metadata about the resource

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[implicitRules](StructureDefinition-openelis-specimen-definitions.html#Specimen.implicitRules "A reference to a set of rules that were followed when the resource was constructed, and which must be understood when processing the content. Often, this is a reference to an implementation guide that defines the special rules along with other profiles etc.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

A set of rules under which this content was created

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[language](StructureDefinition-openelis-specimen-definitions.html#Specimen.language "The base language in which the resource is written.")

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Language of the resource content\
Binding: [CommonLanguages](http://hl7.org/fhir/R4/valueset-languages.html "http://hl7.org/fhir/ValueSet/languages") ([preferred](http://hl7.org/fhir/R4/terminologies.html#preferred "Instances are encouraged to draw from the specified codes for interoperability purposes but are not required to do so to be considered conformant.")): A human language.

|  |  |
|----|----|
| **Additional Bindings** | Purpose |
| [AllLanguages](http://hl7.org/fhir/R4/valueset-all-languages.html "http://hl7.org/fhir/ValueSet/all-languages") | [Max Binding](http://hl7.org/fhir/R4/extension-elementdefinition-maxvalueset.html "A required binding, for use when the binding strength is 'extensible' or 'preferred'") |

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[text](StructureDefinition-openelis-specimen-definitions.html#Specimen.text "A human-readable narrative that contains a summary of the resource and can be used to represent the content of the resource to a human. The narrative need not encode all the structured data, but is required to contain sufficient detail to make it "clinically safe" for a human to just read the narrative. Resource definitions may define what content should be represented in the narrative to ensure clinical safety.")

0..1

[Narrative](http://hl7.org/fhir/R4/datatypes.html#Narrative)

Text summary of the resource, for human interpretation\
This profile does not constrain the narrative in regard to content, language, or traceability to data elements

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_resource.png "Resource") Specimen.[contained](StructureDefinition-openelis-specimen-definitions.html#Specimen.contained "These resources do not have an independent existence apart from the resource that contains them - they cannot be identified independently, and nor can they have their own independent transaction scope.")

0..\*

Resource

Contained, inline Resources\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.extension "May be used to represent additional information that is not part of the basic definition of the resource. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.modifierExtension "May be used to represent additional information that is not part of the basic definition of the resource and that modifies the understanding of the element that contains it and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer is allowed to define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.[Slices for identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier "Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

External Identifier\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:sampleItemUuid](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid "Slice sampleItemUuid: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

OpenELIS sample item UUID (equals Specimen.id)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.Slices for identifier.identifier:sampleItemUuid.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_uuid

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:sampleItemUuid.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline_slicer.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:sampleItemUuid.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:sampleItemUuid.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.Slices for identifier.[identifier:facility](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility "Slice facility: Id for specimen.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Identifier of the OpenELIS site that produced this resource\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.Slices for identifier.identifier:facility.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .\
Required Pattern: official

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:facility.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/facility_id

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.Slices for identifier.identifier:facility.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_datatype.gif "Data Type") Specimen.Slices for identifier.identifier:facility.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_reference.png "Reference to another Resource") Specimen.Slices for identifier.identifier:facility.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.identifier:facility.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Organization](StructureDefinition-openelis-organization.html))

The site Organization

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[accessionIdentifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier "The identifier assigned by the lab when accessioning specimen(s). This is not necessarily the same as the specimen identifier, depending on local lab procedures.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Order lab number, followed by -{sortOrder} when the item has one

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.accessionIdentifier.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[use](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.use "The purpose of this identifier.")

?! This element is a modifier element. Σ This element is included in summaries.

0..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

usual \| official \| temp \| secondary \| old (If known)\
Binding: [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html "http://hl7.org/fhir/ValueSet/identifier-use") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Identifies the purpose for this identifier, if known .

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.accessionIdentifier.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.type "A coded type for the identifier that can be used to determine which identifier to use for a specific purpose.")

Σ This element is included in summaries.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Description of identifier\
Binding: [Identifier Type Codes](http://hl7.org/fhir/R4/valueset-identifier-type.html "http://hl7.org/fhir/ValueSet/identifier-type") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): A coded type for an identifier that can be used to determine which identifier to use for a specific purpose.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.system "Establishes the namespace for the value - that is, a URL that describes a set values that are unique.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

The namespace for the identifier value\
Required Pattern: http://openelis-global.org/sampleItem_labNo

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.accessionIdentifier.[value](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.value "The portion of the identifier typically relevant to the user and which is unique within the context of the system.")

Σ This element is included in summaries.

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

The value that is unique\
Example General: 123456

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.accessionIdentifier.[period](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.period "Time period during which identifier is/was valid for use.")

Σ This element is included in summaries.

0..1

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

Time period when id is/was valid for use

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Specimen.accessionIdentifier.[assigner](StructureDefinition-openelis-specimen-definitions.html#Specimen.accessionIdentifier.assigner "Organization that issued/manages the identifier.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Organization](http://hl7.org/fhir/R4/organization.html))

Organization that issued id (may be just text)

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[status](StructureDefinition-openelis-specimen-definitions.html#Specimen.status "The availability of the specimen.")

?! This element is a modifier element. S This element must be supported. Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

available \| unavailable \| unsatisfactory \| entered-in-error\
Binding: [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html "http://hl7.org/fhir/ValueSet/specimen-status") ([required](http://hl7.org/fhir/R4/terminologies.html#required "To be conformant, the concept in this element SHALL be from the specified value set.")): Codes providing the status/availability of a specimen.

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.type "The kind of material that forms the specimen.")

S This element must be supported. Σ This element is included in summaries.

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of material that forms the specimen\
Binding: [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html "http://terminology.hl7.org/ValueSet/v2-0487") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The type of the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.type.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_slice.png "Slice Definition") Specimen.type.[Slices for coding](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding "A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Slice: Unordered, Open by value:system\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer-open.png)![](icon_slice_item.png "Slice Item") Specimen.type.Slices for coding.[coding:oeSampleType](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType "Slice oeSampleType: A reference to a code defined by a terminology system.")

S This element must be supported. Σ This element is included in summaries.

1..1

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

OpenELIS sample type (local abbreviation)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_extension_simple.png "Simple Extension") Specimen.type.Slices for coding.coding:oeSampleType.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\
Slice: Unordered, Open by value:url\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[system](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.system "The identification of the code system that defines the meaning of the symbol in the code.")

Σ This element is included in summaries.

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Required Pattern: http://openelis-global.org/sampleType

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[version](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.version "The version of the code system which was used when choosing this code. Note that a well-maintained code system does not need the version reported, because the meaning of codes is consistent across versions. However this cannot consistently be assured, and when the meaning is not guaranteed to be consistent, the version SHOULD be exchanged.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[code](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.code "A symbol in syntax defined by the system. The symbol may be a predefined code or an expression in a syntax defined by the coding system (e.g. post-coordination).")

Σ This element is included in summaries.

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[display](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.display "A representation of the meaning of the code in the system, following the rules of the system.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end_slice.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.Slices for coding.coding:oeSampleType.[userSelected](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.coding:oeSampleType.userSelected "Indicates that this coding was chosen by a user directly - e.g. off a pick list of available items (codes or displays).")

Σ This element is included in summaries.

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.type.[text](StructureDefinition-openelis-specimen-definitions.html#Specimen.type.text "A human language representation of the concept as seen/selected/uttered by the user who entered the data and/or which represents the intended meaning of the user.")

Σ This element is included in summaries.

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[subject](StructureDefinition-openelis-specimen-definitions.html#Specimen.subject "Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device.")

S This element must be supported. Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS Patient](StructureDefinition-openelis-patient.html))

Where the specimen came from. This may be from patient(s), from a location (e.g., the source of an environmental sample), or a sampling of a substance or a device

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.[receivedTime](StructureDefinition-openelis-specimen-definitions.html#Specimen.receivedTime "Time when specimen was received for processing or testing.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

The time when specimen was received for processing

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[parent](StructureDefinition-openelis-specimen-definitions.html#Specimen.parent "Reference to the parent (source) specimen which is used when the specimen was either derived from or a component of another specimen.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Specimen](http://hl7.org/fhir/R4/specimen.html))

Specimen from which this specimen originated\

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.[request](StructureDefinition-openelis-specimen-definitions.html#Specimen.request "Details concerning a service request that required a specimen to be collected.")

S This element must be supported.

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([OpenELIS ServiceRequest](StructureDefinition-openelis-service-request.html))

Every test ordered on this sample item\

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[collection](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection "Details concerning the specimen collection.")

S This element must be supported.

0..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Collection details

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_extension_simple.png "Simple Extension") Specimen.collection.[Slices for extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension "An Extension")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extension\
Slice: Unordered, Open by value:url\
\
Slicing Note: The rules on this element (including its children) apply to all the slices, but are not repeated in them

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end_slicer.png)![](icon_slice_item.png "Slice Item") Specimen.collection.Slices for extension.[extension:gps](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.extension:gps "Extension URL = https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps")

S This element must be supported.

0..1

(Complex)

Collection location (GPS)\
URL: [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.collection.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.collection.[collector](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collector "Person who collected the specimen.")

Σ This element is included in summaries.

0..1

[Reference](http://hl7.org/fhir/R4/references.html)([Practitioner](http://hl7.org/fhir/R4/practitioner.html) \| [PractitionerRole](http://hl7.org/fhir/R4/practitionerrole.html))

Who collected the specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.collection.[collected\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.collected%5Bx%5D "Time when specimen was collected from subject - the physiologically relevant time.")

S This element must be supported. Σ This element is included in summaries.

0..1

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

Collection time

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[duration](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.duration "The span of time over which the collection of a specimen occurred.")

Σ This element is included in summaries.

0..1

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

How long it took to collect specimen

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[quantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.quantity "The quantity of specimen collected; for instance the volume of a blood sample, or the physical measurement of an anatomic pathology sample.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

The quantity of specimen collected\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[method](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.method "A coded value specifying the technique that is used to perform the procedure.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Technique used to perform collection\
Binding: [FHIRSpecimenCollectionMethod](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html "http://hl7.org/fhir/ValueSet/specimen-collection-method") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): The technique that is used to perform the procedure.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.[bodySite](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.bodySite "Anatomical location from which the specimen was collected (if subject is a patient). This is the target site.  This element is not used for environmental specimens.")

S This element must be supported.

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Anatomical collection site\
Binding: [SNOMEDCTBodyStructures](http://hl7.org/fhir/R4/valueset-body-site.html "http://hl7.org/fhir/ValueSet/body-site") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Codes describing anatomical locations. May include laterality.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.collection.[fastingStatus\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.collection.fastingStatus%5Bx%5D "Abstinence or reduction from some or all food, drink, or both, for a period of time prior to sample collection.")

Σ This element is included in summaries.

0..1

Whether or how long patient abstained from food and/or drink\
Binding: [hl7VS-relevantClincialInformation](http://terminology.hl7.org/7.4.0/ValueSet-v2-0916.html "http://terminology.hl7.org/ValueSet/v2-0916") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the fasting status of the patient.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.collection.fastingStatus\[x\].fastingStatusCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.collection.fastingStatus\[x\].fastingStatusDuration

[Duration](http://hl7.org/fhir/R4/datatypes.html#Duration)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[processing](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing "Details concerning processing and processing steps for the specimen.")

0..\*

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Processing and processing step details\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.processing.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.processing.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.[description](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.description "Textual description of procedure.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Textual description of procedure

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.processing.[procedure](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.procedure "A coded value specifying the procedure used to process the specimen.")

0..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Indicates the treatment step applied to the specimen\
Binding: [SpecimenProcessingProcedure](http://hl7.org/fhir/R4/valueset-specimen-processing-procedure.html "http://hl7.org/fhir/ValueSet/specimen-processing-procedure") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type indicating the technique used to process the specimen.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_reference.png "Reference to another Resource") Specimen.processing.[additive](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.additive "Material used in the processing step.")

0..\*

[Reference](http://hl7.org/fhir/R4/references.html)([Substance](http://hl7.org/fhir/R4/substance.html))

Material used in the processing step\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.processing.[time\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.processing.time%5Bx%5D "A record of the time or period when the specimen processing occurred.  For example the time of sample fixation or the period of time the sample was in formalin.")

0..1

Date and time of specimen processing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.processing.time\[x\].timeDateTime

[dateTime](http://hl7.org/fhir/R4/datatypes.html#dateTime)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.processing.time\[x\].timePeriod

[Period](http://hl7.org/fhir/R4/datatypes.html#Period)

![](tbl_spacer.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.[container](StructureDefinition-openelis-specimen-definitions.html#Specimen.container "The container holding the specimen.  The recursive nature of containers; i.e. blood in tube in tray in rack is not addressed here.")

S This element must be supported.

1..1

[BackboneElement](http://hl7.org/fhir/R4/datatypes.html#BackboneElement)

Direct container of specimen (tube/slide, etc.)\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.[id](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.id "Unique id for the element within a resource (for internal references). This may be any string value that does not contain spaces.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_extension_simple.png "Simple Extension") Specimen.container.[extension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.extension "May be used to represent additional information that is not part of the basic definition of the element. To make the use of extensions safe and manageable, there is a strict set of governance  applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension.")

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_modifier_extension_simple.png "Simple Extension") Specimen.container.[modifierExtension](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.modifierExtension "May be used to represent additional information that is not part of the basic definition of the element and that modifies the understanding of the element in which it is contained and/or the understanding of the containing element's descendants. Usually modifier elements provide negation or qualification. To make the use of extensions safe and manageable, there is a strict set of governance applied to the definition and use of extensions. Though any implementer can define an extension, there is a set of requirements that SHALL be met as part of the definition of the extension. Applications processing a resource are required to check for modifier extensions.

Modifier extensions SHALL NOT change the meaning of any elements on Resource or DomainResource (including cannot change the meaning of modifierExtension itself).")

?! This element is a modifier element. Σ This element is included in summaries.

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Extensions that cannot be ignored even if unrecognized\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[identifier](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.identifier "Id for container. There may be multiple; a manufacturer's bar code, lab assigned identifier, etc. The container ID may differ from the specimen id in some circumstances.")

Σ This element is included in summaries.

0..\*

[Identifier](http://hl7.org/fhir/R4/datatypes.html#Identifier)

Id for the container\

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.[description](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.description "Textual description of the container.")

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Textual description of the container

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_datatype.gif "Data Type") Specimen.container.[type](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.type "The type of container associated with the specimen (e.g. slide, aliquot, etc.).")

1..1

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

Kind of container directly associated with specimen\
Binding: [SpecimenContainerType](http://hl7.org/fhir/R4/valueset-specimen-container-type.html "http://hl7.org/fhir/ValueSet/specimen-container-type") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Type of specimen container.\
Required Pattern: At least the following

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin-open.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.[coding](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.coding)

1..\*

[Coding](http://hl7.org/fhir/R4/datatypes.html#Coding)

Code defined by a terminology system\
Fixed Value: (Complex)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[id](http://hl7.org/fhir/R4/element-definitions.html#Element.id)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Unique id for inter-element referencing

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.type.coding.[extension](http://hl7.org/fhir/R4/element-definitions.html#Element.extension)

0..\*

[Extension](http://hl7.org/fhir/R4/extensibility.html#Extension)

Additional content defined by implementations

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[system](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.system)

1..1

[uri](http://hl7.org/fhir/R4/datatypes.html#uri)

Identity of the terminology system\
Fixed Value: http://snomed.info/sct

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[version](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.version)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Version of the system - if relevant

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[code](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.code)

1..1

[code](http://hl7.org/fhir/R4/datatypes.html#code)

Symbol in syntax defined by the system\
Fixed Value: 434711009

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_fixed.gif "Fixed Value") Specimen.container.type.coding.[display](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.display)

1..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Representation defined by the system\
Fixed Value: Specimen container (physical object)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.coding.[userSelected](http://hl7.org/fhir/R4/datatypes-definitions.html#Coding.userSelected)

0..1

[boolean](http://hl7.org/fhir/R4/datatypes.html#boolean)

If this coding was chosen directly by the user

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vline.png)![](tbl_vjoin_end.png)![](icon_primitive.png "Primitive Data Type") Specimen.container.type.[text](http://hl7.org/fhir/R4/datatypes-definitions.html#CodeableConcept.text)

0..1

[string](http://hl7.org/fhir/R4/datatypes.html#string)

Plain text representation of the concept

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[capacity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.capacity "The capacity (volume or other measure) the container may contain.")

[C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Container volume or size\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.[specimenQuantity](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.specimenQuantity "The quantity of specimen in the container; may be volume, dimensions, or other appropriate measurements, depending on the specimen type.")

S This element must be supported. [C](http://hl7.org/fhir/R4/conformance-rules.html#constraints "This element has or is affected by constraints ( sqty-1 )")

0..1

[SimpleQuantity(4.0.1)](http://hl7.org/fhir/R4/datatypes.html#SimpleQuantity "Quantity")

Quantity of specimen within container\
Constraints: sqty-1

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_vjoin_end-open.png)![](icon_choice.gif "Choice of Types") Specimen.container.[additive\[x\]](StructureDefinition-openelis-specimen-definitions.html#Specimen.container.additive%5Bx%5D "Introduced substance to preserve, maintain or enhance the specimen. Examples: Formalin, Citrate, EDTA.")

0..1

Additive associated with container\
Binding: [hl7VS-additivePreservative](http://terminology.hl7.org/7.4.0/ValueSet-v2-0371.html "http://terminology.hl7.org/ValueSet/v2-0371") ([example](http://hl7.org/fhir/R4/terminologies.html#example "Instances are not expected or even encouraged to draw from the specified value set.  The value set merely provides examples of the types of concepts intended to be included.")): Substance added to specimen container.

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.container.additive\[x\].additiveCodeableConcept

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

![](tbl_spacer.png)![](tbl_vline.png)![](tbl_blank.png)![](tbl_vjoin_end.png)![](icon_reference.png "Reference to another Resource") Specimen.container.additive\[x\].additiveReference

[Reference](http://hl7.org/fhir/R4/references.html#Reference)([Substance](http://hl7.org/fhir/R4/substance.html))

![](tbl_spacer.png)![](tbl_vjoin.png)![](icon_datatype.gif "Data Type") Specimen.[condition](StructureDefinition-openelis-specimen-definitions.html#Specimen.condition "A mode or state of being that describes the nature of the specimen.")

S This element must be supported. Σ This element is included in summaries.

0..\*

[CodeableConcept](http://hl7.org/fhir/R4/datatypes.html#CodeableConcept)

State of the specimen\
Binding: [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html "http://terminology.hl7.org/ValueSet/v2-0493") ([extensible](http://hl7.org/fhir/R4/terminologies.html#extensible "To be conformant, the concept in this element SHALL be from the specified value set if any of the codes within the value set can apply to the concept being communicated.  If the value set does not cover the concept (based on human review), alternate codings (or, data type allowing, text) may be included instead.")): Codes describing the state of the specimen.\

![](tbl_spacer.png)![](tbl_vjoin_end.png)![](icon_datatype.gif "Data Type") Specimen.[note](StructureDefinition-openelis-specimen-definitions.html#Specimen.note "To communicate any details or issues about the specimen or during the specimen collection. (for example: broken vial, sent with patient, frozen).")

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
| Specimen.language | Base | [preferred](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bpreferred%5D) | [Common Languages](http://hl7.org/fhir/R4/valueset-languages.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:sampleItemUuid.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:sampleItemUuid.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.identifier:facility.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​use | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [IdentifierUse](http://hl7.org/fhir/R4/valueset-identifier-use.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.accessionIdentifier.​type | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [IdentifierType](http://hl7.org/fhir/R4/valueset-identifier-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.status | Base | [required](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Brequired%5D) | [SpecimenStatus](http://hl7.org/fhir/R4/valueset-specimen-status.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-specimenType](http://terminology.hl7.org/7.4.0/ValueSet-v2-0487.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.collection.​method | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [FHIR Specimen Collection Method](http://hl7.org/fhir/R4/valueset-specimen-collection-method.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​bodySite | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [SNOMED CT Body Structures](http://hl7.org/fhir/R4/valueset-body-site.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.collection.​fastingStatus\[x\] | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-relevantClincialInformation](http://terminology.hl7.org/7.4.0/ValueSet-v2-0916.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.processing.​procedure | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen processing procedure](http://hl7.org/fhir/R4/valueset-specimen-processing-procedure.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.type | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [Specimen Container Type](http://hl7.org/fhir/R4/valueset-specimen-container-type.html) | 📍4.0.1 | [FHIR Std.](https://hl7.org/fhir/R4/) |
| Specimen.container.additive\[x\] | Base | [example](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bexample%5D) | [hl7VS-additivePreservative](http://terminology.hl7.org/7.4.0/ValueSet-v2-0371.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |
| Specimen.condition | Base | [extensible](http://hl7.org/fhir/R4/terminologies.html#Enumeration%5Bextensible%5D) | [hl7VS-specimenCondition](http://terminology.hl7.org/7.4.0/ValueSet-v2-0493.html) | 📦3.0.0 | [THO v7.4](http://terminology.hl7.org/7.4.0) |

#### Constraints

|        |           |             |                 |                |
|--------|-----------|-------------|-----------------|----------------|
| **Id** | **Grade** | **Path(s)** | **Description** | **Expression** |

This structure is derived from [Specimen](http://hl7.org/fhir/R4/specimen.html)

**Summary**

Mandatory: 15 elements(2 nested mandatory elements)\
Must-Support: 20 elements

**Structures**

This structure refers to these other structures:

- [OpenELIS Organization (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-organization)](StructureDefinition-openelis-organization.html)
- [OpenELIS Patient (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-patient)](StructureDefinition-openelis-patient.html)
- [OpenELIS ServiceRequest (https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/openelis-service-request)](StructureDefinition-openelis-service-request.html)

**Extensions**

This structure refers to these extensions:

- [https://digi-uw.github.io/openelis-global2-fhir-ig/StructureDefinition/collection-location-gps](StructureDefinition-collection-location-gps.html)

**Slices**

This structure defines the following [Slices](http://hl7.org/fhir/R4/profiling.html#slices):

- The element 1 is sliced based on the value of Specimen.identifier
- The element 1 is sliced based on the value of Specimen.type.coding

 

Other representations of profile: [CSV](../StructureDefinition-openelis-specimen.csv), [Excel](../StructureDefinition-openelis-specimen.xlsx), [Schematron](../StructureDefinition-openelis-specimen.sch)

IG © 2021+ [OpenELIS Global (Digital Initiatives Group, University of Washington)](https://openelis-global.org). Package org.openelisglobal.fhir#0.2.2 based on [FHIR 4.0.1](http://hl7.org/fhir/R4/). Generated 2026-10-14 \
Links: [Table of Contents](toc.html) \| [QA Report](../qa.html)
