<div id="segment-header" class="segment">

<div class="container">

<a href="http://hl7.org/fhir" id="logo" data-no-external="true"><img src="./assets/images/fhir-logo-www.png" width="249" height="60" alt="logo fhir" /></a>

<div id="hl7-status">

**Release 4**

</div>

<div id="hl7-nav">

<a href="http://www.hl7.org" id="hl7-logo" data-no-external="true"><img src="./assets/images/hl7-logo.png" width="42" height="50" alt="visit the hl7 website" /></a>

</div>

<div id="hl7-nav">

<a href="http://hl7.org/fhir/R4/searchform.html" id="hl7-logo" data-no-external="true"><img src="./assets/images/search.png" alt="Search FHIR" /></a>

</div>

</div>

<div class="container">

</div>

</div>

<div id="segment-navbar" class="segment">

<div id="stripe">

</div>

<div class="container">

<div class="container">

<span class="icon-bar"> </span> <span class="icon-bar"> </span> <span class="icon-bar"> </span>

<a href="index.html" class="navbar-brand hidden">FHIR</a>

<div class="nav-collapse collapse navbar-inverse-collapse">

- [Home](./index.html)
- [Getting Started](./modules.html)
- [Documentation](./documentation.html)
- [Resources](./resourcelist.html)
- [Profiles](./profilelist.html)
- [Extensions](./extensibility-registry.html)
- [Operations](./operationslist.html)
- [Terminologies](./terminologies-systems.html)

</div>

</div>

</div>

</div>

<div id="segment-breadcrumb" class="segment">

<div class="container">

- [![](workflow.png) Workflow](workflow-module.html)
- **Workflow Communication Patterns**

</div>

</div>

<div id="segment-content" class="segment">

<div class="container">

<div class="row">

<div class="inner-wrapper">

<div class="col-12">

This page is part of the FHIR Specification (v4.0.1: R4 - Mixed [Normative](https://confluence.hl7.org/display/HL7/HL7+Balloting "Normative Standard") and [STU](https://confluence.hl7.org/display/HL7/HL7+Balloting "Standard for Trial-Use")) in it's permanent home (it will always be available at this URL). The current version which supercedes this version is [5.0.0](http://hl7.org/fhir/index.html). For a full list of available versions, see the [Directory of published versions <img src="external.png" style="text-align: baseline" />](http://hl7.org/fhir/directory.html). Page versions: [R5](http://hl7.org/fhir/R5/workflow-communications.html) [R4B](http://hl7.org/fhir/R4B/workflow-communications.html) **R4** [R3](http://hl7.org/fhir/STU3/workflow-communications.html)

|  |  |  |
|----|----|----|
| <a href="http://www.hl7.org/Special/committees/fiwg/index.cfm" data-_target="blank">FHIR Infrastructure <img src="external.png" style="text-align: baseline" /></a> Work Group | [Maturity Level](versions.html#maturity): 2 | [Standards Status](versions.html#std-process): [Trial Use](versions.html#std-process) |

- [Overview](workflow.html)
- [Communication Patterns](#)
- [Ad-hoc Workflow Patterns](workflow-ad-hoc.html)
- [Workflow Management Patterns](workflow-management.html)
- [Examples](workflow-examples.html)

<span id="root"></span>

## <span class="sectioncount">12.6 <span id="12.6"></span> </span> Workflow Execution and Communication Patterns <a href="workflow-communications.html#12.6" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

As described in previous sections, many FHIR resources can be used within workflows without using FHIR to manage the execution of the workflows. When we want to manage workflow execution with FHIR, there are several mechanisms available. In addition to managing workflow with FHIR, there are also cases where management of workflow execution is not necessary, and supporting workflow becomes simply the use of the [resource patterns](workflow.html#respatterns) in an ad-hoc fashion. In deciding how best to interoperate around workflow with FHIR, there are several considerations:

- Is sharing of the state of the workflow necessary among the participants?
- Which paradigm do you want to use (REST, messaging, services, a mix)?
- Who owns/manages the various resources involved in the workflow (placer, filler, another participant)?
- Is there infrastructure in place to support polling, push notifications via subscriptions or both?
- Is there a need for confirmation that the desired performer agrees to act, or can that be presumed?
- Is there a need to negotiate whether/how the requested action will be performed?
- Can the requesting and performing system communicate directly? Are they able to post to each other's servers (if using REST)?
- Is there an ability/need to have a queue server to facilitate workflow execution?
- How many potential actors are involved?
- Will the workflow always be directed or is there a pool of potential performers who could choose to perform the requested action?

The answers to these (and other) questions will guide the selection of communication patterns to be used for a specific interoperability use case. It is recommended that domain workgroups analyze the support for workflow execution within their domains and provide recommendations for an appropriate subset of patterns, with a discussion on where and how to use them. Implementation guides, by their nature, should prescribe which patterns to use for workflow execution management.

<span id="commpatternsoverview"></span>

### <span class="sectioncount">12.6.1</span> Communication Patterns Conventions <a href="workflow-communications.html#commpatternsoverview" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

This section highlights some of the more common patterns and identifies their characteristics and limitations and provides recommendations on when each approach may be most useful or relevant. Please note that this list of patterns is not exhaustive. Patterns can be combined in various ways and there are likely some possibilities we haven't thought about yet (feel free to submit additional patterns using the 'submit a change' link at the bottom of the page). As well, the recommendations given here are just that - recommendations. Implementers are free to choose which patterns they wish to support. Because of this, tight interoperability around workflow execution (as with any other tight interoperability using FHIR) will depend on communicating participants doing some up-front negotiation around how they plan to support workflow execution or all communicating partners will need to adhere to an implementation guide that sets out clear interoperability expectations.

Prior to reviewing this list of options, readers are encouraged to be familiar with the following pages and resources: [REST](http.html), [messaging](messaging.html), [operations](operations.html), [services](services.html) and the [Subscription](subscription.html) resource.

The scenarios used to illustrate the patterns below make use of a few conventions:

- The focus here is on a "request" and the actioning of that request. Almost all workflows can be broken down to a sequence of these steps, though the responsibilities of the different parties may shift for each interaction and there can be more than two parties involved in the overall workflow
- The request could be as simple as "please look at this information" and the response could be as simple as an implicit "it's been looked at" or the request could be for some more involved action that may include reporting back multiple interim and final steps
- The requester is referred to as the "placer" and the performer is referred to as the "filler", which are often seen as order-specific terms. However, in this context, the terms hold whether the request is expressed as a proposal, plan or full-blown order
- Each of the patterns defines the set of steps involved in processing the request, lists some of the benefits and limitations associated with the approach, provides a scenario to illustrate the use of the pattern, and then makes recommendations about when the pattern is most appropriate
- The descriptions of these patterns focus on the notion of requesting fulfillment of a request. However most of these patterns are also applicable to requests for status change, requests for information, etc. If a pattern is limited in the types of execution it can trigger, this will be noted in the "limitations" section.

### <span class="sectioncount">12.6.2 <span id="12.6.2"></span> </span> Workflow State <a href="workflow-communications.html#12.6.2" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

One of the key distinguishing characteristics in the patterns below is whether the pattern supports the tracking of the workflow's state by both the placer and the filler. The workflow state is represented by the [Task](task.html) resource. The [Task state machine](task.html#statemachine), which is also presented here, shows the use of [Task.status](task-definitions.html#Task.status) to represent the general infrastructure state of the Task resource.

![Diagram showing typical state machine for the Task resource](task-state-machine.svg)

The combination of [Task.status](task-definitions.html#Task.status), [Task.statusReason](task-definitions.html#Task.statusReason) and [Task.businessStatus](task-definitions.html#Task.businessStatus) provide the mechanism for tracking the workflow state. The following two examples illustrate how that could be accomplished with regards of specific workflows. Note that these examples avoid any specificity on where the described resources exist, or any reference to a specific communication pattern. The goal of the examples is to demonstrate the use of the Task attributes to represent the workflow state.

#### <span class="sectioncount">12.6.2.1 <span id="12.6.2.1"></span> </span> Example: Workflow states for a lab order for a blood test <a href="workflow-communications.html#12.6.2.1" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

The following table shows the steps for a simple blood test order, and the corresponding values of the Task attributes. A lot of details on other attributes have been omitted in order to focus on the state changes.

| Workflow step | [Task.status](task-definitions.html#Task.status) | [Task.statusReason](task-definitions.html#Task.statusReason) | [Task.businessStatus](task-definitions.html#Task.businessStatus) |
|----|----|----|----|
| Provider orders a blood test for a patient. A [ServiceRequest](servicerequest.html) resource is created to represent the order, and a [Task](task.html) resource is created to represent the request to the lab. [Task.basedOn](task-definitions.html#Task.basedOn) points to the ServiceRequest instance. | Requested | New order | Ordered |
| The lab accepts the order. | Accepted | Able to perform the test. | Accepted |
| The patient is at the lab, and blood is drawn. | In progress | Obtained the specimen | Specimen available |
| Work on the blood sample is in progress, preliminary results are available, a [DiagnosticReport](diagnosticreport.html) resource is created, and [Task.output.value\[1\]](task-definitions.html#Task.output.value_x_) references the DiagnosticReport resource. | In progress | Preliminary results available | Preliminary results |
| Final results are available | Complete | Final results are available | Final results |

#### <span class="sectioncount">12.6.2.2 <span id="12.6.2.2"></span> </span> Example: Workflow states for a referral from a PCP to a specialist <a href="workflow-communications.html#12.6.2.2" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

The following table shows the steps for a referral workflow, and the corresponding values of the Task attributes. A lot of details on other attributes have been omitted in order to focus on the state changes.

<table class="grid">
<colgroup>
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
<col style="width: 25%" />
</colgroup>
<thead>
<tr>
<th>Workflow step</th>
<th><a href="task-definitions.html#Task.status">Task.status</a></th>
<th><a href="task-definitions.html#Task.statusReason">Task.statusReason</a></th>
<th><a href="task-definitions.html#Task.businessStatus">Task.businessStatus</a></th>
</tr>
</thead>
<tbody>
<tr>
<td>Provider A is seeing a patient with a specific complaint. Based on the exam, Provider A refers the patient to a specialist at clinic B. It is an urgent referral, requesting to see the specialist within 4 days. A <a href="servicerequest.html">ServiceRequest</a> resource is created to represent the referral order, and a <a href="task.html">Task</a> resource is created with <a href="task-definitions.html#Task.priority">Task.priority</a> set to Urgent, and <a href="task-definitions.html#Task.restriction.period">Task.restriction.period.end</a> set to 4 days in the future.</td>
<td>Requested</td>
<td>New referral</td>
<td>Referred</td>
</tr>
<tr>
<td>Clinic B receives the referral and puts it on the urgent queue to be reviewed.</td>
<td>Received</td>
<td>Received by organization</td>
<td>Pending</td>
</tr>
<tr>
<td>Upon reviewing the referral, the clinic determines they have no capacity to see the patient within the specified time period, and they decline the referral.</td>
<td>Rejected</td>
<td>Provider unavailable</td>
<td>Declined</td>
</tr>
<tr>
<td>Provider A changes the referral request to clinic C. This creates a new <a href="task.html">Task</a> resource, with the appropriate information</td>
<td>Requested</td>
<td>Changed the referred to provider</td>
<td>Referred</td>
</tr>
<tr>
<td>Clinic C accepts the referral and it is placed on a scheduler's queue.</td>
<td>Accepted</td>
<td>Able to provide the service.</td>
<td>Accepted</td>
</tr>
<tr>
<td>An appointment is scheduled for the patient at Clinic C.</td>
<td>In progress</td>
<td>Appointment scheduled</td>
<td>Scheduled</td>
</tr>
<tr>
<td>Soon after the appointment is scheduled, the patient calls provider A to ask for a different location for the referral appointment, as he lost his transportation, and he cannot reach Clinic C. The provider requests a cancel for the referral.</td>
<td>Suspended</td>
<td>Patient unable to make appointment.</td>
<td>Cancel requested</td>
</tr>
<tr>
<td>Clinic C confirms the cancellation of the existing task.</td>
<td>In progress<br />
Failed</td>
<td>Referral cancelled</td>
<td>Cancelled as requested</td>
</tr>
<tr>
<td>Provider A changes the referral to Clinic D, which is located close to where the patient lives, and can be conveniently reached using public transportation. This creates a new <a href="task.html">Task</a> resource, with the appropriate information.</td>
<td>Requested</td>
<td>Changed the referred to provider</td>
<td>Referred</td>
</tr>
<tr>
<td>Clinic D accepts the referral and it is placed on a scheduler's queue.</td>
<td>Accepted</td>
<td>Able to provide the service.</td>
<td>Accepted</td>
</tr>
<tr>
<td>An appointment is scheduled for the patient at Clinic D.</td>
<td>In progress</td>
<td>Appointment scheduled</td>
<td>Scheduled</td>
</tr>
<tr>
<td>Patient is seen at Clinic D. A diagnosis is made by the specialist, a prescription is given, and a follow-up appointment is made at clinic D. <a href="task-definitions.html#Task.output.value_x_">Task.output.value[1]</a> references a <a href="composition.html">Compositions</a> resource, which contains the encounter summary.</td>
<td>In progress</td>
<td>Intermediary consultation note available</td>
<td>Preliminary notes</td>
</tr>
<tr>
<td>Patient comes for follow-up appointment at clinic D. The specialist is satisfied by the progress the patient has made and creates the final consultation note. <a href="task-definitions.html#Task.output.value_x_">Task.output.value[2]</a> references a <a href="composition.html">Compositions</a> resource, which contains consultation note.</td>
<td>Completed</td>
<td>Final consultation note available</td>
<td>Final notes</td>
</tr>
</tbody>
</table>

<span id="commpatternslist"></span>

### <span class="sectioncount">12.6.3</span> List of patterns <a href="workflow-communications.html#commpatternslist" class="self-link" title="link to here"><img src="data:image/svg+xml;base64,PHN2ZyB2aWV3Ym94PSIwIDAgMTc5MiAxNzkyIiB3aWR0aD0iMjAiIGNsYXNzPSJzZWxmLWxpbmsiIGhlaWdodD0iMjAiPjxwYXRoIGQ9Ik0xNTIwIDEyMTZxMC00MC0yOC02OGwtMjA4LTIwOHEtMjgtMjgtNjgtMjgtNDIgMC03MiAzMiAzIDMgMTkgMTguNXQyMS41IDIxLjUgMTUgMTkgMTMgMjUuNSAzLjUgMjcuNXEwIDQwLTI4IDY4dC02OCAyOHEtMTUgMC0yNy41LTMuNXQtMjUuNS0xMy0xOS0xNS0yMS41LTIxLjUtMTguNS0xOXEtMzMgMzEtMzMgNzMgMCA0MCAyOCA2OGwyMDYgMjA3cTI3IDI3IDY4IDI3IDQwIDAgNjgtMjZsMTQ3LTE0NnEyOC0yOCAyOC02N3ptLTcwMy03MDVxMC00MC0yOC02OGwtMjA2LTIwN3EtMjgtMjgtNjgtMjgtMzkgMC02OCAyN2wtMTQ3IDE0NnEtMjggMjgtMjggNjcgMCA0MCAyOCA2OGwyMDggMjA4cTI3IDI3IDY4IDI3IDQyIDAgNzItMzEtMy0zLTE5LTE4LjV0LTIxLjUtMjEuNS0xNS0xOS0xMy0yNS41LTMuNS0yNy41cTAtNDAgMjgtNjh0NjgtMjhxMTUgMCAyNy41IDMuNXQyNS41IDEzIDE5IDE1IDIxLjUgMjEuNSAxOC41IDE5cTMzLTMxIDMzLTczem04OTUgNzA1cTAgMTIwLTg1IDIwM2wtMTQ3IDE0NnEtODMgODMtMjAzIDgzLTEyMSAwLTIwNC04NWwtMjA2LTIwN3EtODMtODMtODMtMjAzIDAtMTIzIDg4LTIwOWwtODgtODhxLTg2IDg4LTIwOCA4OC0xMjAgMC0yMDQtODRsLTIwOC0yMDhxLTg0LTg0LTg0LTIwNHQ4NS0yMDNsMTQ3LTE0NnE4My04MyAyMDMtODMgMTIxIDAgMjA0IDg1bDIwNiAyMDdxODMgODMgODMgMjAzIDAgMTIzLTg4IDIwOWw4OCA4OHE4Ni04OCAyMDgtODggMTIwIDAgMjA0IDg0bDIwOCAyMDhxODQgODQgODQgMjA0eiIgZmlsbD0ibmF2eSIgLz48L3N2Zz4=" class="self-link" /></a>

The patterns that facilitate the execution of workflow using the [Task](task.html) resource are grouped in the Workflow Management Patterns section. The patterns where no Task resource is used are grouped in the Ad-hoc Workflow Patterns section. The list of patterns is as follows:

|  |
|----|
| [Ad-Hoc Workflow Patterns](workflow-ad-hoc.html) |
| [Option A: Simple RESTful POST or PUT](workflow-ad-hoc.html#optiona) |
| [Option B: Direct POST of request to fulfiller's system](workflow-ad-hoc.html#optionb) |
| [Option C: POST of request to placer/queue server system, receiver uses polling or subscription](workflow-ad-hoc.html#optionc) |
| [Option D: Messaging request from placer to filler & acknowledgment](workflow-ad-hoc.html#optiond) |
| [Option E: Services request from placer to filler & acknowledgment](workflow-ad-hoc.html#optione) |
| [Workflow Management Patterns](workflow-management.html) |
| [Option F: Creation of Task on placer's system](workflow-management.html#optionf) |
| [Option G: POST of Task to fulfiller's system](workflow-management.html#optiong) |
| [Option H: POST of Task to a workflow broker](workflow-management.html#optionh) |
| [Option I: POST of Task to fulfiller's system, POST of sub-Task on placer's system](workflow-management.html#optioni) |
| [Option J: Messaging Task from placer to fulfiller](workflow-management.html#optionj) |
| [Option K: Service request referencing Task from placer to fullfiller](workflow-management.html#optionk) |
| [Additional Scenarios and Variations](workflow-ad-hoc.html#additional) |

TODO: Insert Jose's decision tree here?

</div>

</div>

</div>

</div>

</div>

<div id="segment-footer" class="segment">

<div class="container">

<div class="inner-wrapper">

®© HL7.org 2011+. FHIR Release 4 (Technical Correction \#1) (v4.0.1) generated on Fri, Nov 1, 2019 09:37+1100. <a href="qa.html" style="color: #ffffff">QA Page</a>\
<span style="color: #FFFF77"> Links: <a href="http://hl7.org/fhir/searchform.html" style="color: #b8dcf9">Search <img src="external.png" style="text-align: baseline" /></a> \| <a href="history.html" style="color: #b8dcf9">Version History</a> \| <a href="toc.html" style="color: #b8dcf9">Table of Contents</a> \| <a href="credits.html" style="color: #b8dcf9">Credits</a> \| <a href="https://www.fhir.org/perl/htmldiff.pl?oldfile=http%3A%2F%2Fhl7.org%2Ffhir%2FSTU3%2Fworkflow-communications.html&amp;newfile=http%3A%2F%2Fhl7.org%2Ffhir%2FR4%2Fworkflow-communications.html" style="color: #b8dcf9">Compare to R3 <img src="external.png" style="text-align: baseline" /></a> \| <a href="license.html" rel="license" style="color: #b8dcf9"><img src="cc0.png" style="border-style: none;" alt="CC0" /></a> \| <a href="http://hl7.org/fhir-issues" style="color: #b8dcf9" target="_blank">Propose a change <img src="external.png" style="text-align: baseline" /></a> </span>

</div>

</div>

</div>

<div id="segment-post-footer" class="segment hidden">

<div class="container">

</div>

</div>
