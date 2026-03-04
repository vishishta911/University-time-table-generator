# University Timetable Generator using CSP

## Overview

The **University Timetable Generator** is an AI-based scheduling system that automatically generates class timetables using the **Constraint Satisfaction Problem (CSP)** approach.
The system assigns subjects to available time slots while ensuring that scheduling constraints are satisfied.

This project was developed for a **single department/branch** due to limited dataset availability.

---

## Problem Statement

Creating a university timetable manually is time-consuming and prone to conflicts such as:

* Faculty scheduled for multiple classes at the same time
* Classroom allocation conflicts
* Overlapping subject schedules

This project solves the problem by modeling timetable generation as a **Constraint Satisfaction Problem (CSP)**.

---

## Approach

The timetable generation is treated as a CSP where:

* **Variables:** Class sessions / subjects
* **Domain:** Available time slots and classrooms
* **Constraints:**

  * A faculty member cannot teach two classes at the same time
  * A classroom cannot be assigned to multiple classes simultaneously
  * Each subject must be assigned a valid time slot
  * No overlapping schedules are allowed

The system assigns time slots while checking constraints to generate a **conflict-free timetable**.

---

## Features

* Automated timetable generation
* Conflict detection and prevention
* Constraint-based scheduling
* Simple and extendable design

---

## Technologies Used

* Programming Language: **Python / Java** *(update with what you used)*
* Concept: **Artificial Intelligence – Constraint Satisfaction Problem (CSP)**

---

## Project Scope

The current implementation generates timetables for **a single branch/department**.
The system can be extended to support **multiple departments, additional constraints, and larger datasets**.

---

## Future Improvements

* Support for multiple departments
* Graphical or web-based interface
* Integration with university databases
* Optimization for large-scale scheduling

---

## Author

Vishishta Reddy Kasarla
