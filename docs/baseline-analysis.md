# Baseline Analysis – Trip Service

## Project Overview

The Trip Service project is a legacy Python application. The objective is to improve its internal code structure while preserving existing behavior.

## Identified Code Smells

| No. | Issue | Description |
|---|---|---|
| 1 | Inconsistent naming | The User class uses `friend` and `friends` inconsistently. |
| 2 | Incorrect collection operation | The code uses `.add()` on Python lists instead of `.append()`. |
| 3 | Missing method | `getFriends()` is called but is not defined in the User class. |
| 4 | Hard-wired dependency | The logged-in user is obtained through a directly called function. |
| 5 | Hard-wired dependency | Trip data is retrieved through a directly called database function. |

## Proposed Refactoring Techniques

1. Rename Variable – improve naming consistency.
2. Replace Magic/Incorrect Operations – correct collection handling.
3. Introduce Method – provide a proper friend-access method.
4. Dependency Injection – make user-session dependency replaceable.
5. Dependency Injection – make trip data access replaceable.

## Refactoring Strategy

Characterization tests will be created before modifying existing application behavior. Each refactoring will be performed separately using feature branches and Pull Requests.

## Selected Implementation

`python/tripservice.py`

The idiomatic Python implementation is selected according to the project's original README.
