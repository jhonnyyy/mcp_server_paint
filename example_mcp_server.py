# basic import 
from mcp.server.fastmcp import FastMCP, Image
from mcp.server.fastmcp.prompts import base
from mcp.types import TextContent
from mcp import types
from PIL import Image as PILImage
import math
import sys
from pywinauto.application import Application
import win32gui
import win32con
import time
from win32api import GetSystemMetrics

# instantiate an MCP server client
mcp = FastMCP("Calculator")
paint_app=None
# DEFINE TOOLS

#addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    print("CALLED: add(a: int, b: int) -> int:")
    return int(a + b)

@mcp.tool()
def add_list(l: list) -> int:
    """Add all numbers in a list"""
    print("CALLED: add(l: list) -> int:")
    return sum(l)

# subtraction tool
@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    print("CALLED: subtract(a: int, b: int) -> int:")
    return int(a - b)

# multiplication tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    print("CALLED: multiply(a: int, b: int) -> int:")
    return int(a * b)

#  division tool
@mcp.tool() 
def divide(a: int, b: int) -> float:
    """Divide two numbers"""
    print("CALLED: divide(a: int, b: int) -> float:")
    return float(a / b)

# power tool
@mcp.tool()
def power(a: int, b: int) -> int:
    """Power of two numbers"""
    print("CALLED: power(a: int, b: int) -> int:")
    return int(a ** b)

# square root tool
@mcp.tool()
def sqrt(a: int) -> float:
    """Square root of a number"""
    print("CALLED: sqrt(a: int) -> float:")
    return float(a ** 0.5)

# cube root tool
@mcp.tool()
def cbrt(a: int) -> float:
    """Cube root of a number"""
    print("CALLED: cbrt(a: int) -> float:")
    return float(a ** (1/3))

# factorial tool
@mcp.tool()
def factorial(a: int) -> int:
    """factorial of a number"""
    print("CALLED: factorial(a: int) -> int:")
    return int(math.factorial(a))

# log tool
@mcp.tool()
def log(a: int) -> float:
    """log of a number"""
    print("CALLED: log(a: int) -> float:")
    return float(math.log(a))

# remainder tool
@mcp.tool()
def remainder(a: int, b: int) -> int:
    """remainder of two numbers divison"""
    print("CALLED: remainder(a: int, b: int) -> int:")
    return int(a % b)

# sin tool
@mcp.tool()
def sin(a: int) -> float:
    """sin of a number"""
    print("CALLED: sin(a: int) -> float:")
    return float(math.sin(a))

# cos tool
@mcp.tool()
def cos(a: int) -> float:
    """cos of a number"""
    print("CALLED: cos(a: int) -> float:")
    return float(math.cos(a))

# tan tool
@mcp.tool()
def tan(a: int) -> float:
    """tan of a number"""
    print("CALLED: tan(a: int) -> float:")
    return float(math.tan(a))

# mine tool
@mcp.tool()
def mine(a: int, b: int) -> int:
    """special mining tool"""
    print("CALLED: mine(a: int, b: int) -> int:")
    return int(a - b - b)

@mcp.tool()
def create_thumbnail(image_path: str) -> Image:
    """Create a thumbnail from an image"""
    print("CALLED: create_thumbnail(image_path: str) -> Image:")
    img = PILImage.open(image_path)
    img.thumbnail((100, 100))
    return Image(data=img.tobytes(), format="png")

@mcp.tool()
def strings_to_chars_to_int(string: str) -> list[int]:
    """Return the ASCII values of the characters in a word"""
    print("CALLED: strings_to_chars_to_int(string: str) -> list[int]:")
    return [int(ord(char)) for char in string]

@mcp.tool()
def int_list_to_exponential_sum(int_list: list) -> float:
    """Return sum of exponentials of numbers in a list"""
    print("CALLED: int_list_to_exponential_sum(int_list: list) -> float:")
    return sum(math.exp(i) for i in int_list)

@mcp.tool()
def fibonacci_numbers(n: int) -> list:
    """Return the first n Fibonacci Numbers"""
    print("CALLED: fibonacci_numbers(n: int) -> list:")
    if n <= 0:
        return []
    fib_sequence = [0, 1]
    for _ in range(2, n):
        fib_sequence.append(fib_sequence[-1] + fib_sequence[-2])
    return fib_sequence[:n]


@mcp.tool()
async def draw_rectangle(x1: int, y1: int, x2: int, y2: int) -> dict:
    """Draw a rectangle in Paint from (x1,y1) to (x2,y2)"""
    global paint_app
    try:
        if not paint_app:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Get primary monitor width to adjust coordinates
        primary_width = GetSystemMetrics(0)
        
        # Ensure Paint window is active
        if not paint_window.has_focus():
            paint_window.set_focus()
            time.sleep(0.2)
        
        # Click on the Rectangle tool using the correct coordinates for secondary screen
        paint_window.click_input(coords=(530, 82 ))
        time.sleep(0.2)
        
        # Get the canvas area
        canvas = paint_window.child_window(class_name='MSPaintView')
        
        # Draw rectangle - coordinates should already be relative to the Paint window
        # No need to add primary_width since we're clicking within the Paint window
        canvas.press_mouse_input(coords=(x1+2560, y1))
        canvas.move_mouse_input(coords=(x2+2560, y2))
        canvas.release_mouse_input(coords=(x2+2560, y2))
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Rectangle drawn from ({x1},{y1}) to ({x2},{y2})"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error drawing rectangle: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def draw_rectangle_with_text(text: str) -> dict:
    """
    Complete tool: Opens Windows 11 Paint, draws a rectangle, and adds text inside it.
    
    Args:
        text: The text to write inside the rectangle
    """
    paint_app = None
    
    try:
        print("DEBUG: Step 1 - Starting Paint with UIA backend...")
        path="C:/Program Files/WindowsApps/Microsoft.Paint_11.2507.371.0_x64__8wekyb3d8bbwe/PaintApp/mspaint.exe"
        # CRITICAL: Use 'uia' backend for Windows 11 Paint (UWP app)
        paint_app = Application(backend='uia').start(path)
        time.sleep(3)  # Give Paint time to fully load
        
        print("DEBUG: Paint started successfully")
        
        # Connect to the Paint window
        print("DEBUG: Step 2 - Connecting to Paint window...")
        
        # For Windows 11 Paint, find the main window
        paint_window = paint_app.window(title_re=".*Paint.*")
        paint_window.set_focus()
        time.sleep(1)
        
        print(f"DEBUG: Connected to window: {paint_window.window_text()}")
        
        # Get window dimensions for coordinate calculations
        win_rect = paint_window.rectangle()
        print(f"DEBUG: Window rectangle: {win_rect}")
        
        # Calculate canvas area (adjust for Windows 11 Paint UI)
        canvas_left = win_rect.left + 100
        canvas_top = win_rect.top + 150  # Account for ribbon
        canvas_width = win_rect.width() - 200
        canvas_height = win_rect.height() - 250
        
        print(f"DEBUG: Canvas area calculated: left={canvas_left}, top={canvas_top}, width={canvas_width}, height={canvas_height}")
        
        # STEP 3: Select Rectangle Tool
        print("DEBUG: Step 3 - Selecting Rectangle tool...")
        
        try:
            # Try to find Shapes button using UIA
            shapes_button = paint_window.child_window(title="Shapes", control_type="Button")
            shapes_button.click_input()
            time.sleep(1)
            print("DEBUG: Clicked Shapes button")
            
            # Select Rectangle from the dropdown
            try:
                rectangle_option = paint_window.child_window(title="Rectangle", control_type="ListItem")
                rectangle_option.click_input()
                time.sleep(0.5)
                print("DEBUG: [SUCCESS] Rectangle selected")
            except:
                # Fallback: use coordinates
                # Rectangle is 4th icon: Line, Curve, Oval, Rectangle
                # Icons are ~40-50px apart horizontally
                rect_option_x = win_rect.left + 650 + 150  # Shapes position + offset for 4th icon
                rect_option_y = win_rect.top + 140
                paint_window.click_input(coords=(rect_option_x, rect_option_y))
                time.sleep(0.5)
                print(f"DEBUG: Clicked Rectangle at ({rect_option_x}, {rect_option_y})")
                
        except Exception as e:
            print(f"DEBUG: Using coordinate fallback for Shapes: {e}")
            # Shapes is on the RIGHT side of toolbar
            shapes_x = win_rect.left + 650
            shapes_y = win_rect.top + 100
            
            paint_window.click_input(coords=(shapes_x, shapes_y))
            time.sleep(1)
            print(f"DEBUG: Clicked Shapes at ({shapes_x}, {shapes_y})")
            
            # CRITICAL FIX: Rectangle is the 4th icon
            # Dropdown shows icons horizontally: Line, Curve, Oval, Rectangle
            # Each icon is approximately 40-50 pixels apart
            rect_x = shapes_x + 180  # Move right to 4th icon position (3 icons × 50px)
            rect_y = shapes_y + 60  # Dropdown appears below
            paint_window.click_input(coords=(rect_x, rect_y))
            time.sleep(0.5)
            print(f"DEBUG: Clicked Rectangle at ({rect_x}, {rect_y})")
        
        # STEP 4: Draw Rectangle
        print("DEBUG: Step 4 - Drawing rectangle...")
        
        # Calculate rectangle coordinates
        rect_start_x = canvas_left + int(canvas_width * 0.25)
        rect_start_y = canvas_top + int(canvas_height * 0.25)
        rect_end_x = canvas_left + int(canvas_width * 0.75)
        rect_end_y = canvas_top + int(canvas_height * 0.65)
        
        print(f"DEBUG: Rectangle coordinates: ({rect_start_x}, {rect_start_y}) to ({rect_end_x}, {rect_end_y})")
        
        # Draw rectangle using mouse drag
        paint_window.click_input(coords=(rect_start_x, rect_start_y))
        time.sleep(0.2)
        
        # Press, drag, and release
        from pywinauto.mouse import press, release, move
        move(coords=(rect_start_x, rect_start_y))
        press(button='left', coords=(rect_start_x, rect_start_y))
        time.sleep(0.1)
        move(coords=(rect_end_x, rect_end_y))
        time.sleep(0.1)
        release(button='left', coords=(rect_end_x, rect_end_y))
        time.sleep(1.5)
        
        print("DEBUG: [SUCCESS] Rectangle drawn")
        
        # STEP 5: Select Text Tool
        print("DEBUG: Step 5 - Selecting Text tool...")
        
        try:
            text_button = paint_window.child_window(title="Text", control_type="Button")
            text_button.click_input()
            time.sleep(0.5)
            print("DEBUG: [SUCCESS] Text tool selected")
        except:
            # Fallback coordinates - Text is in Tools section
            text_x = win_rect.left + 420
            text_y = win_rect.top + 100
            paint_window.click_input(coords=(text_x, text_y))
            time.sleep(0.5)
            print(f"DEBUG: Clicked Text at ({text_x}, {text_y})")
        
        # STEP 6: Create Text Box inside Rectangle
        print("DEBUG: Step 6 - Creating text box...")
        
        # Text box coordinates (inside rectangle with padding)
        text_start_x = rect_start_x + 50
        text_start_y = rect_start_y + 50
        text_end_x = rect_end_x - 50
        text_end_y = rect_end_y - 50
        
        print(f"DEBUG: Text box coordinates: ({text_start_x}, {text_start_y}) to ({text_end_x}, {text_end_y})")
        
        # Draw text box
        paint_window.click_input(coords=(text_start_x, text_start_y))
        time.sleep(0.2)
        
        move(coords=(text_start_x, text_start_y))
        press(button='left', coords=(text_start_x, text_start_y))
        time.sleep(0.1)
        move(coords=(text_end_x, text_end_y))
        time.sleep(0.1)
        release(button='left', coords=(text_end_x, text_end_y))
        time.sleep(1)
        
        print("DEBUG: [SUCCESS] Text box created")
        
        # STEP 8: Type the text
        print(f"DEBUG: Step 8 - Typing text: '{text}'")

        time.sleep(0.5)

        # Type the text first
        paint_window.type_keys(text, with_spaces=True)
        time.sleep(0.5)

        # Select all the text and increase size
        try:
            from pywinauto.keyboard import send_keys
            send_keys('^a')  # Select all text
            time.sleep(0.2)
            
            # Press Ctrl+Shift+> multiple times to increase font size
            for _ in range(8):  # Increase size 8 times
                send_keys('^+{>}')
                time.sleep(0.1)
            
            print("DEBUG: Font size increased")
        except Exception as e:
            print(f"DEBUG: Could not increase font size: {e}")

        # Click outside to deselect
        paint_window.click_input(coords=(canvas_left + 30, canvas_top + 30))
        time.sleep(0.5)

        print("DEBUG: [SUCCESS] Text typed")
        
        # Click outside to deselect
        outside_x = canvas_left + 30
        outside_y = canvas_top + 30
        paint_window.click_input(coords=(outside_x, outside_y))
        time.sleep(0.5)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"SUCCESS: Rectangle drawn and text '{text}' added in Windows 11 Paint!"
                )
            ]
        }
        
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print(f"DEBUG: ERROR:\n{error_details}")
        
        # Try to close Paint if there was an error
        if paint_app:
            try:
                paint_app.kill()
            except:
                pass
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error: {str(e)}\n\nFull traceback:\n{error_details}"
                )
            ]
        }

@mcp.tool()
async def test_paint_interaction() -> dict:
    """Test basic Paint interaction to see what works"""
    global paint_app
    try:
        if paint_app is None:
            return {
                "content": [
                    TextContent(
                        type="text",
                        text="Paint is not open. Please call open_paint first."
                    )
                ]
            }
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Ensure Paint window is active
        paint_window.set_focus()
        time.sleep(2)
        
        # Test 1: Try to click somewhere in Paint
        print("DEBUG: Testing basic click...")
        try:
            paint_window.click_input(coords=(300, 300))
            time.sleep(1)
            print("DEBUG: Basic click worked")
        except Exception as e:
            print(f"DEBUG: Basic click failed: {e}")
        
        # Test 2: Try to type something
        print("DEBUG: Testing typing...")
        try:
            paint_window.type_keys("TEST")
            time.sleep(1)
            print("DEBUG: Typing worked")
        except Exception as e:
            print(f"DEBUG: Typing failed: {e}")
        
        # Test 3: Try to draw a simple line
        print("DEBUG: Testing line drawing...")
        try:
            paint_window.press_mouse_input(coords=(100, 100))
            paint_window.move_mouse_input(coords=(200, 200))
            paint_window.release_mouse_input(coords=(200, 200))
            time.sleep(1)
            print("DEBUG: Line drawing worked")
        except Exception as e:
            print(f"DEBUG: Line drawing failed: {e}")
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Paint interaction test completed - check console for debug output"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Test Error: {str(e)}"
                )
            ]
        }

@mcp.tool()
async def open_paint() -> dict:
    """Open Microsoft Paint normally on primary monitor"""
    global paint_app
    try:
        # Use the path you found
        path = "C:/Program Files/WindowsApps/Microsoft.Paint_11.2507.371.0_x64__8wekyb3d8bbwe/PaintApp/mspaint.exe"
        paint_app = Application().start(path)
        time.sleep(2)  # Wait for Paint to open
        
        # Get the Paint window
        paint_window = paint_app.window(class_name='MSPaintApp')
        
        # Just bring to front, don't maximize or move to secondary monitor
        paint_window.set_focus()
        time.sleep(1)
        
        return {
            "content": [
                TextContent(
                    type="text",
                    text="Paint opened successfully on primary monitor"
                )
            ]
        }
    except Exception as e:
        return {
            "content": [
                TextContent(
                    type="text",
                    text=f"Error opening Paint: {str(e)}"
                )
            ]
        }
# DEFINE RESOURCES

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    print("CALLED: get_greeting(name: str) -> str:")
    return f"Hello, {name}!"


# DEFINE AVAILABLE PROMPTS
@mcp.prompt()
def review_code(code: str) -> str:
    return f"Please review this code:\n\n{code}"
    print("CALLED: review_code(code: str) -> str:")


@mcp.prompt()
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]

if __name__ == "__main__":
    # Check if running with mcp dev command
    print("STARTING")
    if len(sys.argv) > 1 and sys.argv[1] == "dev":
        mcp.run()  # Run without transport for dev server
    else:
        mcp.run(transport="stdio")  # Run with stdio for direct execution
