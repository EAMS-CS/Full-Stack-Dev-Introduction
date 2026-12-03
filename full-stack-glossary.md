# Full-Stack Development Glossary

This glossary follows the terminology and architecture overview in the Day 1
slides.

## Core terms

- **Frontend:** The part of an application that users see and interact with,
  usually in a browser.
- **Backend:** Server-side logic, rules, authentication, and APIs.
- **Full stack:** The frontend, backend, and database working together.
- **Algorithm:** A sequence of steps for solving a problem.
- **Data structure:** A way to organize data, such as a list or map.
- **IDE:** An integrated development environment for writing, running, and
  debugging code.
- **API:** An interface that lets programs request information or actions from
  other programs.
- **Framework:** A reusable structure that helps organize an application.
- **Library:** Reusable code that an application can call.
- **Database:** A system for storing application data, such as users, posts, or
  orders.

## The three application layers

| Layer | Responsibility | Example |
| --- | --- | --- |
| Frontend | Displays information and accepts user input | A page with a task list and buttons |
| Backend | Applies rules and responds to requests | Checking a new task before saving it |
| Database | Stores information for later use | Keeping task records |

The slides introduce HTML for page structure, CSS for presentation, and
JavaScript for browser behavior. Their example stack is React for the
frontend, Express for the backend, and PostgreSQL for the database.

## What happens when you open a URL?

1. You enter a URL in the browser.
2. DNS looks up the server's network address.
3. The browser sends a request to the server.
4. The server responds with data or page resources.
5. The browser displays the result.

The browser is the **client**: it sends requests and shows results. The server
runs backend code, answers requests, and may communicate with a database.
`request_flow.py` gives a simplified, offline illustration of this sequence; it
does not perform a real DNS lookup or network request.

## APIs and JSON

An API is like a menu of operations that a frontend can ask a backend to
perform. REST-style APIs commonly use:

- `GET` to read data
- `POST` to create data
- `PUT` to update data
- `DELETE` to remove data

JSON is a text format for exchanging structured data. It can represent values
such as strings, numbers, booleans, lists, and objects. The `api_json.py`
example illustrates these methods and JSON messages using local in-memory data.

## Web and mobile apps

- A **web app** runs in a browser.
- A **native mobile app** is built for a platform, such as iOS or Android.
- A **cross-platform app** uses a shared approach to target multiple mobile
  platforms. The slides mention React Native and Flutter as examples.

An IDE commonly combines an editor, debugger, terminal, and extensions. The
slides show VS Code, IntelliJ, PyCharm, Android Studio, and Xcode as examples.
