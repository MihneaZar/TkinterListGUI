# TkinterListGUI

## Description
Simple Tkinter GUI for displaying and interacting with a list (adding, removing, and deleting elements).

## Setup 
Simply run ```pip install .``` in the root directory, and pip will install this library as an importable Python package. <br>
The package name is ```TkinterListGUI```. <br>
Import with ```from TkinterListGUI import TkinterListGUI```. <br>
Uninstall with ```pip uninstall TkinterListGUI```.

## Implementing a visual interface using TkinterListGUI
The TkinterListGUI class represents the manager for the Tkinter root window in the implementation of a visual interface for displaying and interacting with a list of items. <br>
In the context of TkinterListGUI, an item is represented by a list of Tkinter Widgets (Labels, Buttons, Entries, etc.) which allow interaction with the item. Therefore, for the TkinterListGUI, in practice, the list of items is a list of Widget lists (```list[list[Widget]]```).

## TkinterListGUI Roles
As stated in the previous section, the TkinterListGUI object manages the root window, and has the following roles:
- creating the root window and applying the given configuration options;
- displaying all widgets in the root window:
    - displaying the item widgets and changing which items are displayed when the page is changed or new items are added or deleted; 
    - displaying the button for adding new items, which will call the function provided for adding items;
    - displaying the previous page and next page buttons, when there are pages before/after.
- adding items as provided through the add button function (or by item widgets, if needed);
- destroying the widgets of the items that are deleted — this not only removes them from the root window, but it also frees the memory used by them;
- additionally, it creates the following binds (that can be overwritten through the root bind function):
    - Esc to exit the application;
    - Control+N and ```=``` key to the add button function;
    - left and right arrows to move back and forth through the pages.

The TkinterListGUI object does **not** manage the item widgets beyond displaying, hiding, and destroying them when the item gets deleted. 

## TkinterListGUI in practice
The basic usage of this class is simple, with three main steps:
- creating an instance of the class with the desired configuration options;
- creating the list of items — one list of widgets for each item, depending on the data structure of the items (could be an item name label, an edit button, a delete button, and other interaction widgets, depending on what the items represent);
- calling the ```mainloop``` function (which, in turn, runs the Tkinter root window mainloop) with the starting list of item widgets.

As far as the interactions themselves (including adding and deleting items), they must be implemented separately, since this class only manages the visual aspects of the root window. <br>
Therefore, the TkinterListGUI is not a complete substitute/wrapper for Python's Tkinter library, but it does (hopefully) simplify the solution for creating a simple list manager.

### Important notes
- as stated before, when adding or deleting items, the TkinterListGUI ```changeItemsWidgets``` must be called with: 
    - ```addItems``` as the list of widgets for the new item (or list of list of widgets when adding multiple items);
    - ```deleteItems``` as the index for the deleted item (or list of indexes when deleting multiple items);
    - ```addItems``` and ```deleteItems``` can be used together, as TkinterListGUI will first delete the existing items, then add the new ones;
- quite usefully, by updating the properties of widgets using their ```configure``` function (or through Tkinter variables), the root window will automatically update what is displayed.

### Implementation example
This [Dice Roller](https://github.com/MihneaZar/dice-roller) has a slightly complex implementation which utilises the TkinterListGUI class. <br>
A more practical explanation of how to utilise this interface can be found in its README.

## Additional Information
Class functions and their parameters are explained in the code comments. <br>
Only tested on Windows 11.

-------------------------------------------------------------------------

*Copyright (c) 2026 Mihnea Bogdan Zarojanu*
