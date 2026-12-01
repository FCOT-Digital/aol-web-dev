# 21 - Read records

* Revisit listing users from the database so that you can retrieve data from the backend.
* Retrieve individual records from the backend so that you can display details about a user.

![Full Stack Map](../webdev/20_resource_map.png)

| CRUD   | REST   | SQL    | Description         |
|--------|--------|--------|---------------------|
| CREATE | POST   | INSERT | Create a new record |
| READ   | GET    | SELECT | Retrieve data       |
| UPDATE | PUT    | UPDATE | Completely update   |
| UPDATE | PATCH  | UPDATE | Partially update    |
| DELETE | DELETE | DELETE | Remove a record     |

---

## Predict & Run

1. Open the sample code in your editor.
    * [21_resource_read.py](../webdev/21_resource_read.py)
    * [21_read.html](../webdev/static/21_read.html)
    * [21_read.js](../webdev/static/21_read.js)
1. What will this code do when you run it?
    * *Your answer here.*
1. Run the code and check your prediction.
    * *Your answer here.*
1. What did you do to check your prediction?
    * *Your answer here.*

---

## Inspect

1. What does [21_read.js, lines 9-12](../webdev/static/21_read.js) do?
    * *Your answer here.*
1. What new syntax is used on line 10?
    * *Your answer here.*
1. Research why there are two `await` statements on lines 10 and 11?
    * *Your answer here.*
1. What does [21_resource_read.py, lines 42-54](../webdev/21_resource_read.py) do?
    * *Your answer here.*
1. What new syntax is used on line 42, and what does it do?
    * *Your answer here.*
1. What new SQL command is on line 48, and what does it do?
    * *Your answer here.*

---

## Debug

1. What does [21_resource_read.py, line 49](../webdev/21_resource_read.py) do?
    * *Your answer here.*
1. What about that might be particularly likely to cause a problem?
    * *Your answer here.*
1. Put that bug into line 49, what error(s) do you get?
    * *Your answer here.*

---

## Adapt

1. Which lines are repetitive in [21_resource_read.py](../webdev/21_resource_read.py)?
    * *Your answer here.*
1. What should we do about that?
    * *Your answer here.*
1. Do it.

---

## Make

You can now create entries in a database, list them and read individual records.
Use this to add a sign-up page to your ongoing project.
You should be able to empower users to check their own details.
You might even be able to have a list of users that only admins can see.

---

## Evaluate

1. What can you now do, that you couldn't do at the start of this lesson?
    * *Your answer here.*
