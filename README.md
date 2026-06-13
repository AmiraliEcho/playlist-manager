# Playlist Manager

A playlist management system built using object-oriented programming and custom Python magic methods.

This project explores how Python objects can be designed to behave like native data structures by implementing custom container behavior and playlist management functionality.

---

## Overview

The project implements a custom `Playlist` class capable of storing, managing, and organizing songs while providing an interface similar to Python's built-in containers.

The playlist supports adding, modifying, deleting, searching, and iterating through songs while maintaining a clean object-oriented design.

---

## Key Features

### Song Management

* Add songs to a playlist
* Store title, artist, and genre information
* Prevent duplicate song entries
* Update existing songs
* Remove songs from the playlist

### Container-Like Behavior

The playlist object behaves similarly to Python collections and supports:

* Index-based access
* Membership testing using the `in` operator
* Dynamic length calculation
* Iteration with `for` loops
* Item assignment
* Item deletion

### Interactive Mode

The playlist can operate interactively and accept user input for creating and managing song collections.

### Automatic Organization

Songs are automatically sorted by artist and title to maintain a structured library.

---

## Implemented Magic Methods

| Method         | Purpose                       |
| -------------- | ----------------------------- |
| `__contains__` | Membership testing with `in`  |
| `__len__`      | Return playlist size          |
| `__getitem__`  | Access songs by index         |
| `__setitem__`  | Modify songs by index         |
| `__delitem__`  | Delete songs by index         |
| `__iter__`     | Iterate through songs         |
| `__repr__`     | Object representation         |
| `__call__`     | Interactive playlist creation |

---

## Example Usage

```python
pl = Playlist("My Playlist")

pl.add_song("NDA", "Billie Eilish", "Pop")
pl.add_song("Shape of You", "Ed Sheeran", "Pop")

print("Adele" in pl)

print(pl[1])

del pl[1]
```



## Learning Outcomes

Through this project, I practiced:

* Object-Oriented Programming
* Class Design
* Data Validation
* Custom Container Implementation
* Python Magic Methods
* Iterators and Collection Behavior
* Interactive User Input Handling
* Data Organization and Sorting

---

## Project Goal

The primary goal of this project was to gain a deeper understanding of object-oriented programming by implementing a custom playlist system that extends Python's native behavior through magic methods and container design principles.
