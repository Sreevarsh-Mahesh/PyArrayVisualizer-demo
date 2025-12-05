"""
Simple Array Visualizer - Learn Data Structures
Code-based visualization for understanding static arrays
"""

import tkinter as tk
import time
import threading
import re

class ArrayVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Array Visualizer - Static Array")
        self.root.geometry("1000x600")
        self.root.configure(bg='#d3d3d3')
        
        # Array configuration
        self.array_size = 0
        self.array = []
        self.pointer_index = 0
        self.is_animating = False
        self.animation_speed = 0.4  # seconds
        
        self.setup_ui()
        self.update_code()
        
    def setup_ui(self):
        """Setup the simple UI"""
        # Top section - Array visualization
        top_frame = tk.Frame(self.root, bg='#d3d3d3', height=350)
        top_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        top_frame.pack_propagate(False)
        
        self.canvas = tk.Canvas(
            top_frame,
            bg='#d3d3d3',
            highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Bottom section - Code display
        bottom_frame = tk.Frame(self.root, bg='#1a1a1a', height=200)
        bottom_frame.pack(fill=tk.BOTH, padx=20, pady=(0, 20))
        bottom_frame.pack_propagate(False)
        
        # Code header with play button
        code_header = tk.Frame(bottom_frame, bg='#0066cc', height=35)
        code_header.pack(fill=tk.X)
        code_header.pack_propagate(False)
        
        tk.Label(
            code_header,
            text="CODE",
            font=('Arial', 12, 'bold'),
            bg='#0066cc',
            fg='white',
            anchor='w'
        ).pack(side=tk.LEFT, padx=15, pady=5)
        
        # Play button (triangle)
        play_canvas = tk.Canvas(code_header, width=40, height=35, bg='#0066cc', highlightthickness=0)
        play_canvas.pack(side=tk.RIGHT, padx=10)
        play_canvas.create_polygon(15, 10, 15, 25, 30, 17.5, fill='#00cc00', outline='')
        play_canvas.bind('<Button-1>', lambda e: self.run_code())
        play_canvas.config(cursor='hand2')
        
        # Code text area
        self.code_text = tk.Text(
            bottom_frame,
            font=('Courier', 14),
            bg='#1a1a1a',
            fg='#00ff00',
            wrap=tk.NONE,
            relief=tk.FLAT,
            padx=15,
            pady=15,
            insertbackground='white'
        )
        self.code_text.pack(fill=tk.BOTH, expand=True)
        
    def update_code(self):
        """Initialize code display with default example"""
        code = """# Create a static array
Array = list(5)

# Assign values
Array[0] = 10
Array[2] = 25

# Insert at index (shifts elements right)
insertAt(Array, 1, 99)

# Delete at index (shifts elements left)
deleteAt(Array, 2)"""
        self.code_text.delete('1.0', tk.END)
        self.code_text.insert('1.0', code)
        
    def draw_array(self):
        """Draw the simple array visualization"""
        self.canvas.delete('all')
        
        if self.array_size == 0:
            # Show message when no array exists
            canvas_width = self.canvas.winfo_width()
            canvas_height = self.canvas.winfo_height()
            if canvas_width > 1:
                self.canvas.create_text(
                    canvas_width // 2, canvas_height // 2,
                    text="Create an array using: Array = list(size)",
                    font=('Arial', 16),
                    fill='#666666'
                )
            return
        
        # Get canvas dimensions
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            self.root.after(100, self.draw_array)
            return
        
        # Array block dimensions - adjust based on array size
        max_block_width = 150
        spacing = 10
        border_thickness = 10
        
        # Calculate block width to fit screen
        available_width = canvas_width - 100
        total_spacing = (self.array_size - 1) * spacing + 2 * border_thickness
        block_width = min(max_block_width, (available_width - total_spacing) // self.array_size)
        block_height = 120
        
        total_width = self.array_size * block_width + (self.array_size - 1) * spacing + 2 * border_thickness
        
        # Center the array container
        start_x = (canvas_width - total_width) // 2
        start_y = (canvas_height - block_height - 100) // 2
        
        # Draw outer container (gray border)
        container_x = start_x
        container_y = start_y
        container_width = total_width
        container_height = block_height + 2 * border_thickness
        
        self.canvas.create_rectangle(
            container_x, container_y,
            container_x + container_width, container_y + container_height,
            fill='#999999',
            outline=''
        )
        
        # Draw array blocks
        for i in range(self.array_size):
            x = start_x + border_thickness + i * (block_width + spacing)
            y = start_y + border_thickness
            
            # Draw white block
            self.canvas.create_rectangle(
                x, y, x + block_width, y + block_height,
                fill='white',
                outline=''
            )
            
            # Draw value (centered) - show None or 0 as empty
            value = self.array[i]
            if value is not None and value != 0:
                font_size = 48 if block_width >= 100 else 32
                self.canvas.create_text(
                    x + block_width // 2, y + block_height // 2,
                    text=str(value),
                    font=('Arial', font_size, 'bold'),
                    fill='black'
                )
            
            # Draw memory address above
            addr = 0x0ab12 + (i * 4)
            self.canvas.create_text(
                x + block_width // 2, start_y - 20,
                text=f'x{addr:05x}',
                font=('Arial', 10),
                fill='black'
            )
            
            # Draw index below
            self.canvas.create_text(
                x + block_width // 2, start_y + container_height + 20,
                text=str(i),
                font=('Arial', 14),
                fill='black'
            )
        
        # Draw pointer (green triangle) below the array
        if 0 <= self.pointer_index < self.array_size:
            pointer_x = start_x + border_thickness + self.pointer_index * (block_width + spacing) + block_width // 2
            pointer_y = start_y + container_height + 50
            
            # Draw green triangle pointing up
            self.canvas.create_polygon(
                pointer_x, pointer_y,           # bottom point
                pointer_x - 20, pointer_y + 30,  # bottom left
                pointer_x + 20, pointer_y + 30,  # bottom right
                fill='#00aa00',
                outline=''
            )
    
    def move_pointer_to(self, target_index):
        """Move pointer directly to target index (no traversal)"""
        if 0 <= target_index < self.array_size:
            self.pointer_index = target_index
            self.draw_array()
            self.root.update()
            time.sleep(self.animation_speed)
    
    def parse_and_execute(self, code):
        """Parse and execute user code with animations"""
        lines = code.strip().split('\n')
        
        for line in lines:
            line = line.strip()
            
            # Skip empty lines and comments
            if not line or line.startswith('#'):
                continue
            
            try:
                # Parse: Array = list(size)
                match = re.match(r'Array\s*=\s*list\s*\(\s*(\d+)\s*\)', line)
                if match:
                    size = int(match.group(1))
                    self.create_array(size)
                    continue
                
                # Parse: Array[index] = value
                match = re.match(r'Array\s*\[\s*(\d+)\s*\]\s*=\s*(-?\d+)', line)
                if match:
                    index = int(match.group(1))
                    value = int(match.group(2))
                    self.assign_value(index, value)
                    continue
                
                # Parse: insertAt(Array, index, value)
                match = re.match(r'insertAt\s*\(\s*Array\s*,\s*(\d+)\s*,\s*(-?\d+)\s*\)', line)
                if match:
                    index = int(match.group(1))
                    value = int(match.group(2))
                    self.insert_at(index, value)
                    continue
                
                # Parse: deleteAt(Array, index)
                match = re.match(r'deleteAt\s*\(\s*Array\s*,\s*(\d+)\s*\)', line)
                if match:
                    index = int(match.group(1))
                    self.delete_at(index)
                    continue
                    
            except Exception as e:
                self.show_error(f"Error executing: {line}\n{str(e)}")
                break
    
    def create_array(self, size):
        """Create a new static array with given size"""
        if size <= 0 or size > 20:
            self.show_error("Array size must be between 1 and 20")
            return
        
        self.array_size = size
        self.array = [0] * size  # Initialize with zeros (representing empty slots)
        self.pointer_index = 0
        self.draw_array()
        time.sleep(self.animation_speed)
    
    def assign_value(self, index, value):
        """Assign value to array index - pointer jumps directly"""
        if index < 0 or index >= self.array_size:
            self.show_error(f"Index {index} out of bounds (0-{self.array_size-1})")
            return
        
        # Move pointer directly to target index
        self.move_pointer_to(index)
        
        # Assign value
        self.array[index] = value
        self.draw_array()
        time.sleep(self.animation_speed)
    
    def insert_at(self, index, value):
        """Insert value at index in static array (shifts elements right)"""
        if index < 0 or index >= self.array_size:
            self.show_error(f"Index {index} out of bounds (0-{self.array_size-1})")
            return
        
        # Move pointer to insertion point
        self.move_pointer_to(index)
        
        # Shift elements right (traverse from end to index)
        for i in range(self.array_size - 1, index, -1):
            self.pointer_index = i
            self.draw_array()
            time.sleep(self.animation_speed * 0.5)
            
            # Shift element
            self.array[i] = self.array[i - 1]
            self.draw_array()
            time.sleep(self.animation_speed * 0.5)
        
        # Insert new value at index
        self.pointer_index = index
        self.array[index] = value
        self.draw_array()
        time.sleep(self.animation_speed)
    
    def delete_at(self, index):
        """Delete value at index in static array (shifts elements left)"""
        if index < 0 or index >= self.array_size:
            self.show_error(f"Index {index} out of bounds (0-{self.array_size-1})")
            return
        
        # Move pointer to deletion point
        self.move_pointer_to(index)
        
        # Clear the value
        self.array[index] = 0
        self.draw_array()
        time.sleep(self.animation_speed)
        
        # Shift elements left (traverse from index to end)
        for i in range(index, self.array_size - 1):
            self.pointer_index = i
            self.draw_array()
            time.sleep(self.animation_speed * 0.5)
            
            # Shift element
            self.array[i] = self.array[i + 1]
            self.draw_array()
            time.sleep(self.animation_speed * 0.5)
        
        # Clear last element
        self.array[self.array_size - 1] = 0
        self.pointer_index = self.array_size - 1
        self.draw_array()
        time.sleep(self.animation_speed)
    
    def show_error(self, message):
        """Display error message in canvas"""
        error_label = tk.Label(
            self.canvas,
            text=f"❌ {message}",
            bg='#ffcccc',
            fg='#cc0000',
            font=('Arial', 12, 'bold'),
            padx=20,
            pady=10
        )
        self.canvas.create_window(
            self.canvas.winfo_width() // 2,
            30,
            window=error_label
        )
        self.root.update()
        time.sleep(2)
        error_label.destroy()
    
    def run_code(self):
        """Execute the user's code with animations"""
        if self.is_animating:
            return
        
        # Get code from text widget
        code = self.code_text.get('1.0', tk.END)
        
        # Run in thread
        thread = threading.Thread(target=self._run_animation, args=(code,))
        thread.daemon = True
        thread.start()
    
    def _run_animation(self, code):
        """Animation thread for code execution"""
        self.is_animating = True
        
        # Reset array first
        self.array_size = 0
        self.array = []
        self.pointer_index = 0
        self.draw_array()
        time.sleep(0.5)
        
        # Parse and execute code
        self.parse_and_execute(code)
        
        self.is_animating = False

def main():
    root = tk.Tk()
    app = ArrayVisualizer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
