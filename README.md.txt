# Secure Code Review - CodeAlpha Internship

## Project Overview

This project takes a closer look at the security of a Python login system that has some weaknesses. It points out the big problems with the system and shows how to make it secure using the best methods.

---

## Objectives

* Perform secure code review
* Identify vulnerabilities
* Demonstrate exploitation
* Implement secure coding practices

---

## Vulnerable Application

The original application contains multiple security flaws:

### Identified Vulnerabilities

* SQL Injection
* Plain Text Password Storage
* Lack of Input Validation

---

## Exploitation

The application is vulnerable to SQL Injection attacks.

Example:
Password: ' OR '1'='1

This allows unauthorized login without valid credentials.

---

## Secure Implementation

A secure version of the application was developed with the following improvements:

* Parameterized Queries
* Password Hashing using bcrypt
* Secure Authentication Logic

---

## Tools & Technologies

* Python
* SQLite
* bcrypt

---

## Conclusion

This project highlights the importance of secure coding practices and demonstrates how common vulnerabilities can be exploited and mitigated effectively.