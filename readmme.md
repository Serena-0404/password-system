# Password Strength Checker and Authentication System

## Project Overview

This project implements a simple authentication system that demonstrates basic cyber security principles. The system allows a user to register with a username and password and later authenticate using secure login credentials.

## Security Features

The system performs password strength validation to ensure that users create strong passwords. A valid password must be at least eight characters long and contain uppercase letters, lowercase letters, and numeric characters. This helps prevent the use of weak and easily guessable passwords.

To protect user credentials, passwords are hashed using the SHA-256 algorithm before being stored. Plain-text passwords are never saved in the system. During login, the entered password is hashed and compared with the stored hash to authenticate the user.

The application also includes input validation and access control logic to ensure that only registered users with correct credentials are granted access. The use of multiple classes improves system organization and demonstrates secure software design practices.