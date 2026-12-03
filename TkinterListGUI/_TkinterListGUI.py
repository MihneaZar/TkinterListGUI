# TODO: the function that actually creates the interface:
# -> remove all previous item widgets, and the '+', '<', and '>' buttons 
# -> add item widgets row by row, widget by widget, in the grid
# -> add '+' in column 0, next row after last shown item, 
# -> add '<' in column 0, row lastRow, and '>' in column columnNo - 1, row lastRow 

from typing import Callable, NoReturn, Union, Self
from tkinter import Tk, Widget
from tkinter.font import Font

class TkinterListGUI:
    """Class for a Tkinter interface allowing interactions with a list of items.
    One item represents one row in the interface, with its own list of widgets (for things like deleting, editing, and interacting with it).
    Each item can have any number of any types of widgets. The widgets (such as Buttons, Labels, and Texts) are given as a list of lists.
    Each sublist represent a list item.
    """

    def __init__(self, rootGeometry: str = "1500x800", resizeable: Union[bool, (bool, bool)] = True, rootTitle: str = "Tkinter List GUI", 
                 addFunction: Callable[[Self], NoReturn] = None, addText: str = '+', itemsShown: int = 3, columnNo: int = 4, buttonFont: Font = ("Arial", 20)):
        """Initializes Tkinter interface.
        Since the root needs to be initialised before the widgets can be created, the widgets can be added through the setItemsWidgets function.
        Then, mainloop will start the Tkinter mainloop for the GUI.

        Important Notes: 
            - changing widget properties through the configure function or with Tkinter variables automatically updates what is shown in the GUI 
              (e.g. changing the text of a Label with label.configure(text=new_text) will change the actual displayed text to new_text, if the label is currently displayed;
            - this interface does not add the delete button for the items, and the class does not implement the adding/editing interface; 
            - when an item is added or deleted, setItemsWidgets should be called with the new lists of widgets.

        Args:
            rootGeometry (str): the size of the root window, provided as string, for the Tk.geometry function.
                                By default, 1500x800.
            
            resizeable (bool | (bool, bool)): whether the root window can be resized by user.
                                              If touple, the first value is applied to width, and the second to height.
                                              If bool, the value is applied to both dimensions.
                                              By default, both width and height are resizeable.

            rootTitle (str): title for the root window.

            addFunction((TkinterListGUI) -> NoReturn): the function for adding a new item to the list when the '+' button is pressed.
                                                       If None, the '+' button will not be added to the interface.
                                                       If not None, it will be called when the '+' button is pressed (or when '=' is typed on keyboard).
                                                       The function takes a TkinterListGUI object as an argument, since when a new item is added to the list,
                                                       setItemsWidgets should be called to update the GUI's list of widgets.

            addText (str): the text to be displayed for the '+' (add item) button.
                           By default, '+'.
                                                       
            itemsShown (int): the number of items to be shown at a time in the GUI.
                              By default, 3.

            columnNo (int): the number of columns that the root window will be split into.
                            This should be the maximum expected number of columns for any of the items in the list.
                            By default, 4.

                            TODO (not implemented, will consider if should be) 
                            Setting it to None will update each row based on the number of item widgets, so they are always centered.
                            !! would be better to add a centerLessWidgets=False so that, if the number of widgets is lower than columnNo, 
                            it reconfigures the row (don't know if it's possible, actually) 

            buttonFont (Font): the tkinter.font.Font for the '+', '<', and '>' buttons (add item, previous page, next page).

        Returns:
            TkinterListGUI object.
            
        """

        # transforming resizeable given as bool into (bool, bool), since that is what root.resizeable expects
        resizeable = (resizeable, resizeable) if isinstance(resizeable, bool) else resizeable

        # setting root configuration
        root = Tk()
        root.geometry(rootGeometry)
        root.resizable(resizeable)
        root.title(rootTitle)

        # setting internal properties
        self._root = root
        self._itemsWidgets = []         # starting with an empty list of item widgets
        self._addFunction = addFunction
        self._addText = addText
        self._itemsShown = itemsShown
        self._columnNo = columnNo
        self._firstItemShown = 0         # the index of the first item currently shown in the GUI
        self._buttonFont = buttonFont

        # setting root grid
        # this splits the root window into rows of equal height: one for each item, and one for the '<' and '>' buttons (previous and next page)
        for row in range(itemsShown + 1):
            root.rowconfigure(row, weight=1)

        # additional row for the '+' button (adding new item)
        if addFunction:
            # +2 since +1 was already added for the '<' and '>'
            # since this just configures the height of the rows, the order does not matter
            root.rowconfigure(itemsShown+2, weight=1)

        # this splits the root window into columns of equal width
        for column in range(columnNo): 
            root.columnconfigure(column, weight=1)

    def getRoot(self):
        """Returns the Tkinter root window object (Tk), needed to create Widgets inside it.
        
        """
        return self._root

    def setItemsWidgets(self, itemsWidgets: list[list[Widget]]):
        """Set the widget lists for each item in the interface list, and update the GUI accordingly.
        Called before the TkinterListGUI runs the Tkinter mainloop.
        Needs to be called by the functions that add and remove items in the list.
        By using either the Widget configure function or Tkinter variables, the widgets displayed in the GUI will update visually on their own.
        That way, this function doesn't need to be called when properties like a Label's text or font are changed. 

        Args:
            itemWidgets(list[list[Widget]]): each sublist represents the list of Widgets of an item.
        
        """
        self._itemsWidgets = itemsWidgets

    def mainloop(self, itemsWidgets: list[list[Widget]] = None):
        """Runs the Tkinter mainloop function.
        Once this function is called, the GUI is displayed. 
        The Tkinter mainloop function is blocking, so any configuration should be done beforehand.

        Args:
            itemWidgets(list[list[Widget]]): each sublist represents the list of Widgets of an item.
                                             If provided, it will also run the setItemsWidgets function.

        """
        if itemsWidgets is not None:
            self.setItemsWidgets(itemsWidgets)
        
        self._root.mainloop()