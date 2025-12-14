import tkinter as tk
from tkinter import messagebox
from stack import Stack
from queue import Queue


class DataStructureVisualizer:
    """Main application for visualizing Stack and Queue data structures"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Data Structures Visualizer")
        self.root.geometry("1200x650")
        self.root.configure(bg="#1a1a1a")
        
        # Try to set icon if available
        try:
            self.root.iconbitmap("dsa.ico")
        except:
            pass
        
        # Initialize data structures
        self.stack = Stack()
        self.queue = Queue()
        self.current_structure = "stack"
        
        # Setup UI
        self.setup_ui()
        self.update_visualization()
    
    def setup_ui(self):
        """Initialize all UI components"""
        # Main container
        main_container = tk.Frame(self.root, bg="#1a1a1a")
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left sidebar
        self.setup_sidebar(main_container)
        
        # Right visualization area
        self.setup_visualization_area(main_container)
    
    def setup_sidebar(self, parent):
        """Create the left sidebar with controls"""
        sidebar = tk.Frame(parent, bg="#2a2a2a", width=320)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        sidebar.pack_propagate(False)
        
        # Data Structures section
        ds_label = tk.Label(sidebar, text="DATA STRUCTURES", 
                           bg="#2a2a2a", fg="#888", font=("Arial", 9, "bold"))
        ds_label.pack(anchor=tk.W, padx=20, pady=(10, 10))
        
        # Stack button
        self.stack_btn_frame = tk.Frame(sidebar, 
                                        bg="#3a3a3a" if self.current_structure == "stack" else "#2a2a2a")
        self.stack_btn_frame.pack(fill=tk.X, padx=5, pady=2)
        self.stack_btn_frame.bind("<Button-1>", lambda e: self.switch_structure("stack"))
        
        stack_label = tk.Label(self.stack_btn_frame, text="≡  Stack",
                              bg="#3a3a3a" if self.current_structure == "stack" else "#2a2a2a",
                              fg="white" if self.current_structure == "stack" else "#aaa",
                              font=("Arial", 11), cursor="hand2")
        stack_label.pack(side=tk.LEFT, padx=15, pady=12)
        stack_label.bind("<Button-1>", lambda e: self.switch_structure("stack"))
        
        if self.current_structure == "stack":
            arrow = tk.Label(self.stack_btn_frame, text="›", 
                           bg="#3a3a3a", fg="white", font=("Arial", 12))
            arrow.pack(side=tk.RIGHT, padx=15)
        
        # Queue button
        self.queue_btn_frame = tk.Frame(sidebar,
                                        bg="#3a3a3a" if self.current_structure == "queue" else "#2a2a2a")
        self.queue_btn_frame.pack(fill=tk.X, padx=5, pady=2)
        self.queue_btn_frame.bind("<Button-1>", lambda e: self.switch_structure("queue"))
        
        queue_label = tk.Label(self.queue_btn_frame, text="≡  Queue",
                              bg="#3a3a3a" if self.current_structure == "queue" else "#2a2a2a",
                              fg="white" if self.current_structure == "queue" else "#aaa",
                              font=("Arial", 11), cursor="hand2")
        queue_label.pack(side=tk.LEFT, padx=15, pady=12)
        queue_label.bind("<Button-1>", lambda e: self.switch_structure("queue"))
        
        if self.current_structure == "queue":
            arrow = tk.Label(self.queue_btn_frame, text="›",
                           bg="#3a3a3a", fg="white", font=("Arial", 12))
            arrow.pack(side=tk.RIGHT, padx=15)
        
        # Separator
        tk.Frame(sidebar, bg="#3a3a3a", height=1).pack(fill=tk.X, pady=10)
        
        # Operations section
        self.operations_frame = tk.Frame(sidebar, bg="#2a2a2a")
        self.operations_frame.pack(fill=tk.BOTH, expand=True)
        
        if self.current_structure == "stack":
            self.setup_stack_operations()
        else:
            self.setup_queue_operations()
    
    def setup_stack_operations(self):
        """Setup Stack operations controls"""
        for widget in self.operations_frame.winfo_children():
            widget.destroy()
        
        ops_label = tk.Label(self.operations_frame, text="STACK OPERATIONS",
                            bg="#2a2a2a", fg="#888", font=("Arial", 9, "bold"))
        ops_label.pack(anchor=tk.W, padx=10, pady=(5, 10))
        
        # Push Element
        tk.Label(self.operations_frame, text="Push Element",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, anchor=tk.W)
        
        push_frame = tk.Frame(self.operations_frame, bg="#2a2a2a")
        push_frame.pack(padx=10, pady=5, fill=tk.X)
        
        self.push_entry = tk.Entry(push_frame, bg="#3a3a3a", fg="white",
                                   insertbackground="white", font=("Arial", 10),
                                   relief=tk.FLAT, borderwidth=2)
        self.push_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        self.push_entry.insert(0, "Enter value...")
        self.push_entry.bind("<FocusIn>", lambda e: self.clear_placeholder(self.push_entry))
        self.push_entry.bind("<FocusOut>", lambda e: self.restore_placeholder(self.push_entry))
        self.push_entry.bind("<Return>", lambda e: self.push_element())
        
        push_btn = tk.Button(push_frame, text="+", command=self.push_element,
                            bg="#0066cc", fg="white", font=("Arial", 12, "bold"),
                            relief=tk.FLAT, cursor="hand2", width=3)
        push_btn.pack(side=tk.LEFT, padx=(5, 0), ipady=5)
        
        # Pop Element
        tk.Label(self.operations_frame, text="Pop Element",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        pop_btn = tk.Button(self.operations_frame, text="⟵  Pop", command=self.pop_element,
                           bg="#3a3a3a", fg="white", font=("Arial", 10),
                           relief=tk.FLAT, cursor="hand2")
        pop_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Peek
        tk.Label(self.operations_frame, text="Peek (Top)",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        peek_btn = tk.Button(self.operations_frame, text="👁  View Top", command=self.peek_element,
                            bg="#3a3a3a", fg="white", font=("Arial", 10),
                            relief=tk.FLAT, cursor="hand2")
        peek_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Clear
        tk.Label(self.operations_frame, text="Clear All",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        clear_btn = tk.Button(self.operations_frame, text="🗑  Clear Stack", command=self.clear_structure,
                             bg="#3a3a3a", fg="#ff6b6b", font=("Arial", 10),
                             relief=tk.FLAT, cursor="hand2")
        clear_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Status info
        tk.Frame(self.operations_frame, bg="#2a2a2a").pack(fill=tk.BOTH, expand=True)
        
        self.create_status_display()
    
    def setup_queue_operations(self):
        """Setup Queue operations controls"""
        for widget in self.operations_frame.winfo_children():
            widget.destroy()
        
        ops_label = tk.Label(self.operations_frame, text="QUEUE OPERATIONS",
                            bg="#2a2a2a", fg="#888", font=("Arial", 9, "bold"))
        ops_label.pack(anchor=tk.W, padx=10, pady=(5, 10))
        
        # Enqueue Element
        tk.Label(self.operations_frame, text="Enqueue Element",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, anchor=tk.W)
        
        enqueue_frame = tk.Frame(self.operations_frame, bg="#2a2a2a")
        enqueue_frame.pack(padx=10, pady=5, fill=tk.X)
        
        self.enqueue_entry = tk.Entry(enqueue_frame, bg="#3a3a3a", fg="white",
                                      insertbackground="white", font=("Arial", 10),
                                      relief=tk.FLAT, borderwidth=2)
        self.enqueue_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        self.enqueue_entry.insert(0, "Enter value...")
        self.enqueue_entry.bind("<FocusIn>", lambda e: self.clear_placeholder(self.enqueue_entry))
        self.enqueue_entry.bind("<FocusOut>", lambda e: self.restore_placeholder(self.enqueue_entry))
        self.enqueue_entry.bind("<Return>", lambda e: self.enqueue_element())
        
        enqueue_btn = tk.Button(enqueue_frame, text="+", command=self.enqueue_element,
                               bg="#0066cc", fg="white", font=("Arial", 12, "bold"),
                               relief=tk.FLAT, cursor="hand2", width=3)
        enqueue_btn.pack(side=tk.LEFT, padx=(5, 0), ipady=5)
        
        # Dequeue Element
        tk.Label(self.operations_frame, text="Dequeue Element",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        dequeue_btn = tk.Button(self.operations_frame, text="⟵  Dequeue", command=self.dequeue_element,
                               bg="#3a3a3a", fg="white", font=("Arial", 10),
                               relief=tk.FLAT, cursor="hand2")
        dequeue_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Peek
        tk.Label(self.operations_frame, text="Peek (Front)",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        peek_btn = tk.Button(self.operations_frame, text="👁  View Front", command=self.peek_element,
                            bg="#3a3a3a", fg="white", font=("Arial", 10),
                            relief=tk.FLAT, cursor="hand2")
        peek_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Clear
        tk.Label(self.operations_frame, text="Clear All",
                bg="#2a2a2a", fg="#ccc", font=("Arial", 10)).pack(padx=10, pady=(15, 5), anchor=tk.W)
        
        clear_btn = tk.Button(self.operations_frame, text="🗑  Clear Queue", command=self.clear_structure,
                             bg="#3a3a3a", fg="#ff6b6b", font=("Arial", 10),
                             relief=tk.FLAT, cursor="hand2")
        clear_btn.pack(padx=10, pady=5, fill=tk.X, ipady=8)
        
        # Status info
        tk.Frame(self.operations_frame, bg="#2a2a2a").pack(fill=tk.BOTH, expand=True)
        
        self.create_status_display()
    
    def create_status_display(self):
        """Create status display at bottom of operations frame"""
        info_frame = tk.Frame(self.operations_frame, bg="#2a2a2a")
        info_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)
        
        tk.Label(info_frame, text="Size:", bg="#2a2a2a", fg="#888",
                font=("Arial", 10)).grid(row=0, column=0, sticky=tk.W)
        
        size = self.stack.size() if self.current_structure == "stack" else self.queue.size()
        self.size_label = tk.Label(info_frame, text=str(size),
                                   bg="#2a2a2a", fg="#0066cc",
                                   font=("Arial", 10, "bold"))
        self.size_label.grid(row=0, column=1, sticky=tk.E)
        
        tk.Label(info_frame, text="Status:", bg="#2a2a2a", fg="#888",
                font=("Arial", 10)).grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        is_active = size > 0
        self.status_label = tk.Label(info_frame,
                                     text="Active" if is_active else "Empty",
                                     bg="#2a2a2a",
                                     fg="#00ff88" if is_active else "#888",
                                     font=("Arial", 10))
        self.status_label.grid(row=1, column=1, sticky=tk.E, pady=(5, 0))
        
        info_frame.columnconfigure(1, weight=1)
    
    def clear_placeholder(self, entry):
        """Clear placeholder text on focus"""
        if entry.get() == "Enter value...":
            entry.delete(0, tk.END)
            entry.config(fg="white")
    
    def restore_placeholder(self, entry):
        """Restore placeholder text on focus out"""
        if not entry.get():
            entry.insert(0, "Enter value...")
            entry.config(fg="#888")
    
    def setup_visualization_area(self, parent):
        """Create the visualization canvas area"""
        viz_frame = tk.Frame(parent, bg="#1a1a1a")
        viz_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Title
        self.title_label = tk.Label(viz_frame, text="STACK VISUALIZATION",
                                    bg="#1a1a1a", fg="#888", font=("Arial", 10, "bold"))
        self.title_label.pack(pady=(5, 2))
        
        self.subtitle_label = tk.Label(viz_frame, text="Last In, First Out (LIFO)",
                                      bg="#1a1a1a", fg="#666", font=("Arial", 9))
        self.subtitle_label.pack(pady=(0, 20))
        
        # Create frame for canvas and scrollbars
        canvas_container = tk.Frame(viz_frame, bg="#1a1a1a")
        canvas_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Create vertical scrollbar
        self.v_scrollbar = tk.Scrollbar(canvas_container, orient="vertical",
                                        bg="#3a3a3a", troughcolor="#2a2a2a",
                                        activebackground="#0066cc", width=15)
        self.v_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Create horizontal scrollbar
        self.h_scrollbar = tk.Scrollbar(canvas_container, orient="horizontal",
                                        bg="#3a3a3a", troughcolor="#2a2a2a",
                                        activebackground="#0066cc")
        self.h_scrollbar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Canvas for visualization
        self.canvas = tk.Canvas(canvas_container, bg="#1a1a1a", highlightthickness=0,
                               yscrollcommand=self.v_scrollbar.set,
                               xscrollcommand=self.h_scrollbar.set)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure scrollbars
        self.v_scrollbar.config(command=self.canvas.yview)
        self.h_scrollbar.config(command=self.canvas.xview)
        
        # Bind mousewheel for scrolling
        self.canvas.bind("<Enter>", self._bind_mousewheel)
        self.canvas.bind("<Leave>", self._unbind_mousewheel)
        
        # Complexity info
        self.complexity_frame = tk.Frame(viz_frame, bg="#2a2a2a")
        self.complexity_frame.pack(side=tk.BOTTOM, pady=10)
        
        self.update_complexity_display()
        
        # Bind canvas configuration to redraw
        self.canvas.bind('<Configure>', lambda e: self.update_visualization())
        
        # Schedule initial draw after window is ready
        self.root.after(100, self.update_visualization)
    
    def update_complexity_display(self):
        """Update complexity display based on current structure"""
        for widget in self.complexity_frame.winfo_children():
            widget.destroy()
        
        if self.current_structure == "stack":
            ops = [("Push", "O(1)"), ("Pop", "O(1)"), ("Peek", "O(1)")]
        else:
            ops = [("Enqueue", "O(1)"), ("Dequeue", "O(1)"), ("Peek", "O(1)")]
        
        for i, (op, comp) in enumerate(ops):
            tk.Label(self.complexity_frame, text=op, bg="#2a2a2a", fg="#888",
                    font=("Arial", 9)).grid(row=0, column=i*2, padx=(15, 5))
            tk.Label(self.complexity_frame, text=comp, bg="#2a2a2a", fg="#00ff88",
                    font=("Arial", 9, "bold")).grid(row=1, column=i*2, padx=(15, 5))
    
    def _bind_mousewheel(self, event):
        """Bind mousewheel to canvas scrolling"""
        if self.current_structure == "stack":
            # Vertical scrolling for stack
            self.canvas.bind_all("<MouseWheel>", self._on_mousewheel_vertical)
            self.canvas.bind_all("<Button-4>", self._on_mousewheel_vertical)
            self.canvas.bind_all("<Button-5>", self._on_mousewheel_vertical)
        else:
            # Horizontal scrolling for queue
            self.canvas.bind_all("<MouseWheel>", self._on_mousewheel_horizontal)
            self.canvas.bind_all("<Shift-MouseWheel>", self._on_mousewheel_horizontal)
            self.canvas.bind_all("<Button-4>", self._on_mousewheel_horizontal)
            self.canvas.bind_all("<Button-5>", self._on_mousewheel_horizontal)
    
    def _unbind_mousewheel(self, event):
        """Unbind mousewheel"""
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Shift-MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")
    
    def _on_mousewheel_vertical(self, event):
        """Handle vertical mousewheel scrolling"""
        if event.num == 5 or event.delta < 0:
            self.canvas.yview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            self.canvas.yview_scroll(-1, "units")
    
    def _on_mousewheel_horizontal(self, event):
        """Handle horizontal mousewheel scrolling"""
        if event.num == 5 or event.delta < 0:
            self.canvas.xview_scroll(1, "units")
        elif event.num == 4 or event.delta > 0:
            self.canvas.xview_scroll(-1, "units")
    
    def switch_structure(self, structure):
        """Switch between Stack and Queue"""
        if structure == self.current_structure:
            return
        
        self.current_structure = structure
        
        # Update sidebar
        self.stack_btn_frame.configure(bg="#3a3a3a" if structure == "stack" else "#2a2a2a")
        self.queue_btn_frame.configure(bg="#3a3a3a" if structure == "queue" else "#2a2a2a")
        
        # Update title
        if structure == "stack":
            self.title_label.configure(text="STACK VISUALIZATION")
            self.subtitle_label.configure(text="Last In, First Out (LIFO)")
            self.setup_stack_operations()
        else:
            self.title_label.configure(text="QUEUE VISUALIZATION")
            self.subtitle_label.configure(text="First In, First Out (FIFO)")
            self.setup_queue_operations()
        
        self.update_complexity_display()
        self.update_visualization()
    
    def push_element(self):
        """Push element to stack"""
        value = self.push_entry.get().strip()
        
        if not value or value == "Enter value...":
            messagebox.showwarning("Invalid Input", "Please enter a value")
            return
        
        self.stack.push(value)
        self.push_entry.delete(0, tk.END)
        self.update_visualization()
    
    def pop_element(self):
        """Pop element from stack"""
        item = self.stack.pop()
        
        if item is None:
            messagebox.showwarning("Empty Stack", "Stack is empty")
        else:
            messagebox.showinfo("Popped", f"Removed: {item}")
        
        self.update_visualization()
    
    def enqueue_element(self):
        """Enqueue element to queue"""
        value = self.enqueue_entry.get().strip()
        
        if not value or value == "Enter value...":
            messagebox.showwarning("Invalid Input", "Please enter a value")
            return
        
        self.queue.enqueue(value)
        self.enqueue_entry.delete(0, tk.END)
        self.update_visualization()
    
    def dequeue_element(self):
        """Dequeue element from queue"""
        item = self.queue.dequeue()
        
        if item is None:
            messagebox.showwarning("Empty Queue", "Queue is empty")
        else:
            messagebox.showinfo("Dequeued", f"Removed: {item}")
        
        self.update_visualization()
    
    def peek_element(self):
        """Peek at the top/front element"""
        if self.current_structure == "stack":
            item = self.stack.peek()
            structure_name = "Stack"
            position = "Top"
        else:
            item = self.queue.peek()
            structure_name = "Queue"
            position = "Front"
        
        if item is None:
            messagebox.showwarning(f"Empty {structure_name}", f"{structure_name} is empty")
        else:
            messagebox.showinfo(f"Peek ({position})", f"{position} element: {item}")
    
    def clear_structure(self):
        """Clear all elements"""
        structure_name = "Stack" if self.current_structure == "stack" else "Queue"
        
        if self.current_structure == "stack":
            if not self.stack.is_empty():
                if messagebox.askyesno(f"Clear {structure_name}", "Remove all elements?"):
                    self.stack.clear()
                    self.update_visualization()
            else:
                messagebox.showinfo(f"Empty {structure_name}", f"{structure_name} is already empty")
        else:
            if not self.queue.is_empty():
                if messagebox.askyesno(f"Clear {structure_name}", "Remove all elements?"):
                    self.queue.clear()
                    self.update_visualization()
            else:
                messagebox.showinfo(f"Empty {structure_name}", f"{structure_name} is already empty")
    
    def update_visualization(self):
        """Update the canvas visualization"""
        self.canvas.delete("all")
        
        if self.current_structure == "stack":
            self.draw_stack()
            size = self.stack.size()
        else:
            self.draw_queue()
            size = self.queue.size()
        
        # Update status
        self.size_label.configure(text=str(size))
        self.status_label.configure(
            text="Active" if size > 0 else "Empty",
            fg="#00ff88" if size > 0 else "#888"
        )
    
    def draw_stack(self):
        """Draw stack visualization"""
        items = self.stack.get_items()
        
        # Get canvas dimensions
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # If canvas not ready, schedule redraw
        if canvas_width < 100:
            self.root.after(50, self.draw_stack)
            return
        
        if not items:
            self.canvas.create_text(
                canvas_width // 2, canvas_height // 2,
                text="Stack is empty\nPush elements to visualize",
                fill="#555", font=("Arial", 12), justify=tk.CENTER
            )
            # Reset scroll region
            self.canvas.configure(scrollregion=(0, 0, canvas_width, canvas_height))
            return
        
        box_width = 260
        box_height = 70
        spacing = 10
        
        x = (canvas_width - box_width) // 2
        
        # Calculate base position
        base_y = 100 + (len(items) * (box_height + spacing))
        
        # Calculate total height needed
        total_height = base_y + 200
        
        # Base label
        self.canvas.create_text(
            canvas_width // 2, base_y + 60,
            text="Base", fill="#666", font=("Arial", 10)
        )
        
        # Draw elements from bottom to top
        for i, value in enumerate(items):
            y = base_y - i * (box_height + spacing)
            is_top = (i == len(items) - 1)
            fill_color = "#0066cc" if is_top else "#3a3a3a"
            
            self.canvas.create_rectangle(
                x, y - box_height,
                x + box_width, y,
                fill=fill_color,
                outline="#555",
                width=2
            )
            
            self.canvas.create_text(
                x + box_width // 2,
                y - box_height // 2,
                text=str(value),
                fill="white",
                font=("Arial", 16, "bold")
            )
            
            self.canvas.create_text(
                x - 30,
                y - box_height // 2,
                text=f"[{i}]",
                fill="#666",
                font=("Arial", 10)
            )
            
            if is_top:
                self.canvas.create_text(
                    x + box_width + 50,
                    y - box_height // 2,
                    text="← Top",
                    fill="#0066cc",
                    font=("Arial", 11, "bold")
                )
        
        # Update scroll region
        self.canvas.configure(scrollregion=(0, 0, canvas_width, total_height))
        
        # Scroll to show the top element
        top_y = base_y - (len(items) - 1) * (box_height + spacing) - box_height
        if top_y < 0:
            self.canvas.yview_moveto(0)
    
    def draw_queue(self):
        """Draw queue visualization"""
        items = self.queue.get_items()
        
        # Get canvas dimensions
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        # If canvas not ready, schedule redraw
        if canvas_width < 100:
            self.root.after(50, self.draw_queue)
            return
        
        if not items:
            self.canvas.create_text(
                canvas_width // 2, canvas_height // 2,
                text="Queue is empty\nEnqueue elements to visualize",
                fill="#555", font=("Arial", 12), justify=tk.CENTER
            )
            # Reset scroll region
            self.canvas.configure(scrollregion=(0, 0, canvas_width, canvas_height))
            return
        
        box_width = 130
        box_height = 130
        spacing = 15
        
        # Fixed starting position
        start_x = 150
        y = canvas_height // 2 - box_height // 2
        
        # Calculate total width needed
        content_width = len(items) * (box_width + spacing) + 300
        
        # Front arrow
        self.canvas.create_text(
            start_x - 80, y + box_height // 2,
            text="Front →", fill="#0066cc",
            font=("Arial", 11, "bold")
        )
        
        # Draw elements
        for i, value in enumerate(items):
            x = start_x + i * (box_width + spacing)
            is_front = (i == 0)
            fill_color = "#0066cc" if is_front else "#3a3a3a"
            
            self.canvas.create_rectangle(
                x, y,
                x + box_width, y + box_height,
                fill=fill_color,
                outline="#555",
                width=2
            )
            
            self.canvas.create_text(
                x + box_width // 2,
                y + box_height // 2,
                text=str(value),
                fill="white",
                font=("Arial", 16, "bold")
            )
            
            self.canvas.create_text(
                x + box_width // 2,
                y + box_height + 20,
                text=f"[{i}]",
                fill="#666",
                font=("Arial", 10)
            )
        
        # Rear arrow
        rear_x = start_x + len(items) * (box_width + spacing) + 40
        self.canvas.create_text(
            rear_x, y + box_height // 2,
            text="← Rear", fill="#0066cc",
            font=("Arial", 11, "bold")
        )
        
        # Update scroll region
        self.canvas.configure(scrollregion=(0, 0, content_width, canvas_height))
        
        # Keep scroll at beginning to show front
        self.canvas.xview_moveto(0)


def main():
    """Entry point for the application"""
    root = tk.Tk()
    app = DataStructureVisualizer(root)
    root.mainloop()


if __name__ == "__main__":
    main()