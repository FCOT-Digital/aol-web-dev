
# 23 - System Boundaries

* Revisiting the system boundaries and layers
* Revisiting key CRUD, SQL and REST terminology

## Starter (Read Only)

![Starter Sequence Diagram](https://github.com/FCOT-Digital/aol-web-dev/blob/main/lessons/webdev/23_starter_sequence_diagram.png?raw=true)

**Discuss the diagram with the person next to you.**

1. What is this diagram communicating?
2. What is the responsibility of each component?
3. What information is being passed between components?
4. Where might GET and POST requests be appropriate?
5. What assumptions are being made about the information received?
6. What could go wrong during this process?

* *Any notes you want to note can go here*

### Stretch (Create, Read, Update)

1. Is there a fundamental flaw in this diagram?
* *Your answer here.*
2. What would you introduce?
* *Your answer here.*

## Tracing Data Through The Web Stack (Create, Read, Update)

Based on your understanding and learning with AL and AC, use the word bank and a process of elimination to finish the annotations on the diagram.
_Multiple terms may apply to a numbered connection._
Be prepared to justify your answers during the class discussion.

![Logical Architecture Diagram](https://github.com/FCOT-Digital/aol-web-dev/blob/main/lessons/webdev/signup_logical_architecture_diagram.png?raw=true)

### Sentence/Word Bank

`Return JSON Response`
`Execute SQL Query (SELECT, INSERT, UPDATE, DELETE)`
`Trigger JavaScript Event Handler`
`Enter URL`
`Render Web Page`
`HTTP GET Request`
`Return Database Query Results`
`Update DOM`
`Execute Client-Side JavaScript`
`Request API Endpoint using fetch()`
`Return HTML, CSS and JS Resources`
`User Interaction`
`HTTP POST, PUT, PATCH or DELETE Request`

1. * *Your answer here.*
2. * *Your answer here.*
3. * *Your answer here.*
4. * *Your answer here.*
5. * *Your answer here.*
6. * *Your answer here.*
7. * *Your answer here.*
8. * *Your answer here.*
9. * *Your answer here.*
10. * *Your answer here.*
11. * *Your answer here.*
12. * *Your answer here.*

*You are not limited to the word bank. Use alternative technical terminology where appropriate.*

### Stretch (Create, Read, Update)
1. [Download the Logical Architecture Diagram](../webdev/23_signup_logical_architecture_diagram.drawio)
2. Open it in [Draw.io](https://app.diagrams.net/).
3. Adapt the architecture to represent the next stage of your Toka Fitness application, including the promotional code functionality.
4. Introduce any additional components and endpoints required.
5. Annotate the connections using appropriate technical terminology.
6. Highlight your changes using a different colour.

*Be prepared to explain your architectural decisions.* 

## Connecting CRUD, REST and SQL (Read, Update)
Complete the table by replacing `??????` with the appropriate CRUD, REST or SQL terminology or description.
*Attempt this task from memory before referring to previous lessons. The purpose is to identify what you know and where you need further practice.*

| CRUD   | REST   | SQL    | Description         |
|--------|--------|--------|---------------------|
| CREATE | POST   | ?????? | Create a new record |
| ?????? | ?????? | SELECT | Retrieve data       |
| UPDATE | PUT    | UPDATE | ????????????        |
| ?????? | PATCH  | UPDATE | Partially update    |
| ?????? | ?????? | ?????? | Remove a record     |


*Once complete, compare your answers with the person next to you and discuss any differences* 

## Evaluate
1. How has today's lesson improved your understanding of how the different layers of a web application communicate?
    * *Your answer here.*
2. Which concepts or terminology from today's lesson are you still unsure about, and why?
    * *Your answer here.*
