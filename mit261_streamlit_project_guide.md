# 🎓 MIT261 Streamlit + MongoDB Development Guide

This document outlines the full project module breakdown based on the provided PDF. Use this as your working development reference while building the Streamlit dashboard.

---

## 🔰 Overview

**Title:** University Interactive Dashboard  
**Tech Stack:** Streamlit (UI), MongoDB Atlas (DB), PyMongo (DB access), Python dotenv (for .env)  
**Database:** `mit261`  
**Main Collections:** `students`, `grades`, `semesters`, `subjects`

---

## 🧱 Application Modules (Sidebar Menu)

### 1. Home
- Welcome message
- Display DB connection status
- List available collections
- Optional dashboard summary (e.g., total students, subjects, etc.)

---

### 2. Registrar Module
- 🎯 Purpose: For managing institutional data (enrollment, academic records)
- **Features:**
  - View and filter student records
  - Add new students (optional)
  - Manage semester/year-level structures
  - Summary by program/year/section

---

### 3. Teacher Module
- 🎯 Purpose: View student lists and encode evaluations
- **Features:**
  - List of subjects taught (by filter or hardcoded demo)
  - Search students by subject or section
  - Input evaluations (if allowed)
  - Display summary per class (headcounts, GPA averages, etc.)

---

### 4. Students Module
- 🎯 Purpose: Query individual student details and generate sheets
- **Sub-options:**

#### 🔹 A. Grade Sheet
- **Inputs:** Student name (search)
- **Display:**
  - Subject-wise grades
  - Semester breakdown (using `$group`, `$sort`)
  - GPA calculation per term
- **MongoDB:** `grades` (possibly with `$lookup` from `subjects`, `semesters`)

#### 🔹 B. Evaluation Sheet
- **Inputs:** Last name, First name, Middle initial
- **Display:**
  - Basic student profile (`students` collection)
  - Evaluation form preview (placeholder)
  - Optional “Save” button (for local testing)

---

## 🧩 Suggested Page Models (by module)

### 📘 Student Model (Collection: `students`)
| Feature | Action |
|--------|--------|
| Create student | Optional form or hardcoded import |
| List students | Paginated or search filter |
| Dashboard metrics | Count by program/year/section |
| View student profile | Based on name search (with regex) |

---

### 📘 Grades Model (Collection: `grades`)
| Feature | Action |
|--------|--------|
| List grades by student | `$match` + `$group` by `StudentID` |
| Calculate GPA | `$avg` per term |
| Summary cards | Average GPA, top subjects, etc. |

---

### 📘 Semesters Model (Collection: `semesters`)
| Feature | Action |
|--------|--------|
| List terms | For filters and joins |
| Used for grouping grades | `$group` by `semester_id` |

---

### 📘 Subjects Model (Collection: `subjects`)
| Feature | Action |
|--------|--------|
| View subject list | Used in grade sheet |
| Subject codes | Useful for dropdown filters |
| Join with grades | For name/description lookup |

---

## 🔗 Integration Plan

| Layer | Role |
|------|------|
| Presentation (UI) | Streamlit components (`st.sidebar`, `st.table`, `st.radio`, `st.metric`, etc.) |
| Logic Layer | Decision trees (`if module == "Students"`, `if option == "Grade Sheet"`, etc.) |
| Data Layer | PyMongo queries using `.find()`, `.aggregate()`, `$lookup`, `$group`, etc. |
| Config Layer | `.env` file loaded via `python-dotenv` |

---

## ✅ Next Steps

1. Implement sidebar routing logic for all modules
2. Start with **Students Module → Grade Sheet**
3. Test DB queries with live data (you’re connected 🎉)
4. Build one module at a time, use this `.md` as your tracker

---
