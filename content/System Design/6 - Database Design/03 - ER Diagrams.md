## Introduction

A university enrolment service is being redesigned, and a meeting stalls on a question that sounds trivial: can a student register twice for the same section?

The registrar says obviously not. A developer says the current design allows it, and has the rows to prove it. Neither can settle the argument from the code, because the rule was never written anywhere; it existed as a shared assumption that the application would check.

A diagram settles it in a minute, in front of both people, and the diagram costs nothing to draw.

**Definition:** An `entity-relationship diagram` represents data entities, their attributes, and the cardinality of the relationships between them, in a form that people who do not read SQL can check.

![Students, courses, sections, and registrations drawn as entities and relationships](images/03_intro_enrolment_entities.png)

## The Notation, and the One Part That Matters Most

Entities become tables, attributes become columns, and relationships carry a cardinality of one-to-one, one-to-many, or many-to-many.

```text
   Course ---< Section ---< Registration >--- Student
     1          many          many              1

   Registration attributes: registered_on, status, grade
   Rule: (student, section) must be unique
```

The `---<` notation reads as "one to many", so one course has many sections, and one section has many registrations.

The critical element is **Registration**, which exists because a student relates to many sections and a section to many students. A many-to-many relationship cannot be stored directly in two tables, so it resolves into a third: an **associative entity**.

That third entity is not a technical artefact. It is where the interesting business attributes live. A registration has a date, a status, and eventually a grade, and none of those belong on the student or on the section. **Drawing the associative entity is what reveals that these attributes exist**, which is the strongest practical argument for drawing the diagram at all.

## From Diagram to Schema, With the Rule Enforced

Reading the code below: the diagram becomes three tables. The line to watch is the `UNIQUE` constraint, because that is the registrar's rule stated in a form the database will enforce. The third insert deliberately violates it.

```sql
CREATE TABLE student (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE section (id INTEGER PRIMARY KEY, course_code TEXT NOT NULL, term TEXT NOT NULL);

-- The associative entity resolving student-to-section, with its own attributes
CREATE TABLE registration (
  id          INTEGER PRIMARY KEY,
  student_id  INTEGER NOT NULL REFERENCES student(id),
  section_id  INTEGER NOT NULL REFERENCES section(id),
  registered  TEXT    NOT NULL,
  status      TEXT    NOT NULL DEFAULT 'active',
  UNIQUE (student_id, section_id)        -- the rule, enforced by the database
);

INSERT INTO student VALUES (1, 'Asha'), (2, 'Bilal');
INSERT INTO section VALUES (10, 'CSE101', '2026-ODD');

INSERT INTO registration (student_id, section_id, registered) VALUES (1, 10, '2026-07-01');
INSERT INTO registration (student_id, section_id, registered) VALUES (2, 10, '2026-07-01');

-- Asha tries to register for the same section twice
INSERT INTO registration (student_id, section_id, registered) VALUES (1, 10, '2026-07-02');

SELECT s.name, r.registered, r.status
FROM registration r JOIN student s ON s.id = r.student_id
ORDER BY s.name;
```

```
Runtime error near line 21: UNIQUE constraint failed: registration.student_id, registration.section_id (19)
name   registered  status
-----  ----------  ------
Asha   2026-07-01  active
Bilal  2026-07-01  active
```

The duplicate was refused and the table holds two rows rather than three. This matters more than it appears, and the reason is the Module 1 lesson arriving again: **if the rule lived only in application code, two simultaneous requests would both pass the check and both insert.** A unique constraint is the only version of this rule that survives concurrency.

![Cardinality, optionality, and the associative entity that resolves many-to-many](images/03_concept_cardinality_associative.png)

## Reading Cardinality Out Loud

<table style="border-collapse: collapse; width: 100%; margin: 1rem 0; font-size: 0.95rem;">
  <thead>
    <tr>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Relationship</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Meaning</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Example</th>
      <th style="border: 1px solid #c8d7ea; padding: 10px 12px; text-align: left; background-color: #dceeff; color: #102a43; font-weight: 700;">Implementation</th>
    </tr>
  </thead>
  <tbody>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One-to-one</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One row relates to at most one row</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">User and profile</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Foreign key with a unique constraint</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">One-to-many</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A parent relates to many children</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Order and line items</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Foreign key on the child</td>
    </tr>
    <tr style="background-color: #ffffff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many-to-many</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Many on both sides</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Students and sections</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An associative table with both keys</td>
    </tr>
    <tr style="background-color: #f7fbff;">
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Recursive</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">An entity relates to itself</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">Employee and manager</td>
      <td style="border: 1px solid #d8e2ef; padding: 9px 12px; vertical-align: top;">A foreign key to the same table</td>
    </tr>
  </tbody>
</table>

A habit that catches roughly half of all cardinality errors: **read every relationship aloud in both directions.** "A section belongs to one course" and "a course has many sections" are both audible, and when one of them sounds wrong it usually is.

The second habit is to mark optionality explicitly, because "may have" and "must have" are different schemas. A registration must have a student, so that column is `NOT NULL`. A registration may not yet have a grade, so that column is nullable. Deciding this per column rather than by default is what stops the null-heavy tables from the previous lesson.

## Where Diagrams Mislead

Three failures recur, and each has a specific consequence.

**Leaving many-to-many unresolved** hides the place where business rules live. If Registration is never drawn, nobody asks where the grade goes or what prevents a duplicate, and both surface later as production questions.

**Drawing physical detail too early** fills the diagram with index names and column types, at which point the registrar cannot read it and the diagram stops being a communication tool. Keep the stakeholder version conceptual.

**Drawing it once** produces something worse than no diagram, because people trust it. A diagram that no longer matches the schema is actively misleading, so either generate it from the database or label it with a date and treat it as historical.

## From Diagram to Schema, Systematically

The translation from a finished diagram to tables is mechanical once you know the rules, which is what makes the diagram worth drawing rather than merely decorative.

**Each entity becomes a table**, with its attributes as columns and a surrogate primary key.

**Each one-to-many relationship becomes a foreign key on the many side.** A section belongs to one course, so `section` carries `course_id`. The direction catches people out: the foreign key always lives on the side that has one parent.

**Each many-to-many becomes a table** with foreign keys to both sides, plus any attributes of the relationship itself, plus usually a unique constraint on the pair.

**Each one-to-one becomes a foreign key with a unique constraint**, on whichever side is optional if one of them is.

**Optionality becomes nullability.** "Must have" is `NOT NULL`; "may have" is nullable. This is the step most often skipped, and skipping it produces the null-heavy tables from the previous lesson.

## Weak Entities and the Rules They Carry

One category deserves naming because it recurs and is easy to model badly.

A **weak entity** cannot exist without its parent and has no meaningful identity apart from it. An order line has no meaning without its order. A registration has no meaning without both a student and a section.

Two consequences follow. The foreign key to the parent is `NOT NULL`, always, because existence without the parent is meaningless rather than merely unusual. And the deletion rule is usually cascade rather than restrict, since deleting an order should remove its lines, whereas deleting a customer should probably be refused while orders exist.

Getting this wrong produces orphan rows: line items whose order was deleted, referencing an identifier that no longer resolves. They are invisible until a report joins to the missing parent and silently drops them, at which point a total is wrong and nobody can explain why.

## Keep the Diagram Honest

A diagram that no longer matches the schema is worse than no diagram, because people trust it and act on it.

Two approaches keep it true. **Generate it from the database**, which most tools can do, so it is always current and its cost is zero after setup. Or **maintain it deliberately and date it**, treating it as a conceptual artefact that shows intent rather than the physical schema, in which case say so on the diagram itself.

What does not work is a hand-drawn physical diagram maintained by goodwill. It is accurate for one release and misleading thereafter.

There is also a useful distinction between the two audiences. The conceptual diagram, with entities, relationships, and cardinality only, is the one to keep on the wall and take to the registrar. The physical one, with types and indexes, is best generated on demand, because it changes with every migration and nobody reads it away from the code.

## The Diagram Is a Conversation, Not a Deliverable

The value of an ER diagram is realised in the twenty minutes somebody spends disagreeing with it, and a diagram nobody has argued about has not yet done its job.

That reframes what a good one looks like. It should be small enough to take in at once, drawn in whatever medium lets you change it while someone is talking, and focused on the entities under discussion rather than the whole system. A wall-sized diagram of ninety tables is a reference document; a four-entity sketch is a design tool.

It also suggests who should be in the room. The registrar found the duplicate-registration rule because she knows enrolment, not because she reads schemas. Domain experts catch cardinality and optionality errors reliably when the diagram is in their vocabulary, and catch nothing at all when it is full of column types.

## Your Turn

Draw the enrolment example yourself: Course, Section, Registration, Student. Resolve the many-to-many, and put at least three attributes on the associative entity.

Then answer the question that opened the lesson, in your own schema. Where is the rule that a student cannot register twice for the same section, and what enforces it? If your answer is "the application checks", write down what happens when two requests arrive in the same millisecond, and then write the constraint that makes the answer safe.

Now extend it with a rule that has a real subtlety: a student may re-register for a section they previously withdrew from. Your simple unique constraint now forbids something legitimate. Work out what the constraint should become, which will lead you either to a partial index on active registrations or to a different model of withdrawal.

Finally, show the diagram to someone who does not program and ask them to describe the rules back to you. Everything they get wrong is a defect in the diagram rather than in them, and the next lesson turns the corrected diagram into a schema that holds under concurrent writes.
