# app.py
#
# Streamlit web app:
# - Stack, Queue, LinkedList implementations
# - Visual interactive demo for operations
# - Big-O complexity viewer
# - Performance benchmarks: predicted vs actual time
# - 1-page analysis text

import time
import math
import random

import streamlit as st
import matplotlib.pyplot as plt


# ==============================
# DATA STRUCTURE IMPLEMENTATIONS
# ==============================

class Stack:
    """
    Simple LIFO stack implemented with a Python list.

    Operations:
        push(x): O(1)
        pop(): O(1)
        peek(): O(1)
        search(x): O(n)
    """
    def __init__(self):
        self._data = []

    def push(self, value):
        self._data.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._data.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty stack")
        return self._data[-1]

    def search(self, value):
        """Return index from top (0 = top) or -1 if not found. O(n)."""
        for i, v in enumerate(reversed(self._data)):
            if v == value:
                return i
        return -1

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def to_list(self):
        """Return elements from bottom to top."""
        return list(self._data)


class Queue:
    """
    Simple FIFO queue using a Python list for clarity.

    Operations:
        enqueue(x): O(1) amortized
        dequeue(): O(n) (because pop(0) shifts elements)
        peek(): O(1)
        search(x): O(n)
    """
    def __init__(self):
        self._data = []

    def enqueue(self, value):
        self._data.append(value)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._data.pop(0)

    def peek(self):
        if self.is_empty():
            raise IndexError("Peek from empty queue")
        return self._data[0]

    def search(self, value):
        """Return index from front (0 = front) or -1 if not found. O(n)."""
        for i, v in enumerate(self._data):
            if v == value:
                return i
        return -1

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def to_list(self):
        """Return elements from front to back."""
        return list(self._data)


class LinkedListNode:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt


class LinkedList:
    """
    Singly linked list with head pointer.

    Operations:
        insert_head(x): O(1)
        append(x): O(n)
        delete_value(x): O(n)
        search(x): O(n)
    """
    def __init__(self):
        self.head = None
        self._size = 0

    def insert_head(self, value):
        node = LinkedListNode(value, self.head)
        self.head = node
        self._size += 1

    def append(self, value):
        new_node = LinkedListNode(value)
        if self.head is None:
            self.head = new_node
            self._size += 1
            return
        cur = self.head
        while cur.next:
            cur = cur.next
        cur.next = new_node
        self._size += 1

    def delete_value(self, value):
        """Delete first occurrence of value. O(n). Return True if deleted."""
        prev = None
        cur = self.head
        while cur:
            if cur.value == value:
                if prev is None:
                    self.head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def search(self, value):
        """Return index of value or -1 if not found. O(n)."""
        idx = 0
        cur = self.head
        while cur:
            if cur.value == value:
                return idx
            idx += 1
            cur = cur.next
        return -1

    def __len__(self):
        return self._size

    def to_list(self):
        out = []
        cur = self.head
        while cur:
            out.append(cur.value)
            cur = cur.next
        return out


# ====================
# COMPLEXITY ANALYZER
# ====================

BIG_O_MAP = {
    "Stack": {
        "push": "O(1)",
        "pop": "O(1)",
        "search": "O(n)",
    },
    "Queue": {
        "enqueue": "O(1)",
        "dequeue": "O(n)",  # list-based implementation detail
        "search": "O(n)",
    },
    "LinkedList": {
        "insert_head": "O(1)",
        "append": "O(n)",
        "delete_value": "O(n)",
        "search": "O(n)",
    },
}


def big_o_function(notation):
    """Return a function f(n) representing the growth rate for plotting."""
    notation = notation.strip().lower()
    if notation == "o(1)":
        return lambda n: 1
    if notation == "o(log n)":
        return lambda n: math.log2(n) if n > 1 else 0
    if notation == "o(n)":
        return lambda n: n
    if notation == "o(n log n)":
        return lambda n: n * (math.log2(n) if n > 1 else 0)
    if notation == "o(n^2)":
        return lambda n: n ** 2
    # default to linear if unknown
    return lambda n: n


def get_big_o(struct_name, operation):
    """Return the Big-O notation string for a given data structure and operation."""
    struct_info = BIG_O_MAP.get(struct_name, {})
    return struct_info.get(operation, "Unknown")


# =========================
# PERFORMANCE BENCHMARKING
# =========================

def benchmark_operation(struct_name, operation, sizes, repetitions=5):
    """
    Benchmark a single operation on the chosen data structure across different sizes.

    Returns dict:
        'sizes', 'times', 'predicted', 'big_o'
    """
    times = []
    predicted = []

    big_o = get_big_o(struct_name, operation)
    f = big_o_function(big_o)

    for n in sizes:
        # Set up structure with n elements
        if struct_name == "Stack":
            s = Stack()
            for i in range(n):
                s.push(i)
            if operation == "push":
                def op():
                    s.push(random.randint(0, n))
            elif operation == "pop":
                def op():
                    if len(s) == 0:
                        s.push(0)
                    s.pop()
            elif operation == "search":
                target = random.randint(0, n)
                def op():
                    s.search(target)
            else:
                raise ValueError("Unknown operation for Stack")

        elif struct_name == "Queue":
            q = Queue()
            for i in range(n):
                q.enqueue(i)
            if operation == "enqueue":
                def op():
                    q.enqueue(random.randint(0, n))
            elif operation == "dequeue":
                def op():
                    if len(q) == 0:
                        q.enqueue(0)
                    q.dequeue()
            elif operation == "search":
                target = random.randint(0, n)
                def op():
                    q.search(target)
            else:
                raise ValueError("Unknown operation for Queue")

        elif struct_name == "LinkedList":
            ll = LinkedList()
            for i in range(n):
                ll.append(i)
            if operation == "insert_head":
                def op():
                    ll.insert_head(random.randint(0, n))
            elif operation == "append":
                def op():
                    ll.append(random.randint(0, n))
            elif operation == "delete_value":
                target = random.randint(0, n)
                def op():
                    ll.delete_value(target)
            elif operation == "search":
                target = random.randint(0, n)
                def op():
                    ll.search(target)
            else:
                raise ValueError("Unknown operation for LinkedList")
        else:
            raise ValueError("Unknown structure")

        # Time the operation
        start = time.perf_counter()
        for _ in range(repetitions):
            op()
        end = time.perf_counter()
        avg_time = (end - start) / repetitions
        times.append(avg_time)
        predicted.append(f(n))

    return {
        "sizes": sizes,
        "times": times,
        "predicted": predicted,
        "big_o": big_o,
    }


def plot_results(result, struct_name, operation):
    """Create a matplotlib chart comparing predicted vs actual times."""
    sizes = result["sizes"]
    actual = result["times"]
    predicted = result["predicted"]

    # Normalize predicted so shapes are comparable
    if max(predicted) != 0:
        scale = max(actual) / max(predicted)
        predicted_scaled = [p * scale for p in predicted]
    else:
        predicted_scaled = predicted

    fig, ax = plt.subplots()
    ax.plot(sizes, actual, marker="o", label="Actual time")
    ax.plot(sizes, predicted_scaled, marker="x", linestyle="--",
            label=f"Predicted ({result['big_o']}, scaled)")
    ax.set_xlabel("Input size n")
    ax.set_ylabel("Time (seconds)")
    ax.set_title(f"{struct_name} - {operation} performance")
    ax.legend()
    fig.tight_layout()
    return fig


# ================================
# STREAMLIT STATE INITIALIZATION
# ================================

def init_session_state():
    if "struct_type" not in st.session_state:
        st.session_state.struct_type = "Stack"
    if "stack" not in st.session_state:
        st.session_state.stack = Stack()
    if "queue" not in st.session_state:
        st.session_state.queue = Queue()
    if "linked_list" not in st.session_state:
        st.session_state.linked_list = LinkedList()
    if "message" not in st.session_state:
        st.session_state.message = ""


def get_current_struct():
    if st.session_state.struct_type == "Stack":
        return st.session_state.stack
    if st.session_state.struct_type == "Queue":
        return st.session_state.queue
    return st.session_state.linked_list


# ==========================
# STREAMLIT VISUAL HELPERS
# ==========================

def render_structure(struct_type, struct):
    items = struct.to_list()
    if not items:
        st.info("Structure is empty.")
        return

    st.write("**Visual representation:**")
    cols = st.columns(len(items))
    for i, (col, value) in enumerate(zip(cols, items)):
        label = ""
        if struct_type == "Stack":
            if i == len(items) - 1:
                label = "Top"
        elif struct_type == "Queue":
            if i == 0:
                label = "Front"
            elif i == len(items) - 1:
                label = "Rear"
        elif struct_type == "LinkedList":
            if i == 0:
                label = "Head"

        with col:
            st.markdown(
                f"""
                <div style="
                    border:1px solid #ccc;
                    padding:10px;
                    text-align:center;
                    border-radius:4px;
                    ">
                    <div><strong>{value}</strong></div>
                    <div style="font-size:12px;color:#555;">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_complexity_table(struct_type):
    st.subheader("Big-O Complexity")
    if struct_type not in BIG_O_MAP:
        st.write("No complexity info.")
        return
    data = BIG_O_MAP[struct_type]
    st.table(
        {
            "Operation": list(data.keys()),
            "Time Complexity": list(data.values()),
        }
    )


# ============
# MAIN APP UI
# ============

def main():
    st.set_page_config(
        page_title="Data Structure Visualizer",
        layout="wide",
    )

    init_session_state()

    st.title("Stack, Queue & Linked List – Visualizer & Complexity Analyzer")
    st.caption("Interactive demo + complexity predictions + performance benchmarks")

    # Sidebar controls (UPDATED)
    with st.sidebar:
        st.header("Controls")

        struct_type = st.selectbox(
            "Data structure",
            ["Stack", "Queue", "LinkedList"],
            index=["Stack", "Queue", "LinkedList"].index(st.session_state.struct_type),
        )
        if struct_type != st.session_state.struct_type:
            st.session_state.struct_type = struct_type

        st.markdown("---")
        st.subheader("Operations")

        value = st.number_input(
            "Value (integer)",
            value=5,
            step=1,
            format="%d",
        )

        struct = get_current_struct()

        # ---- Stack buttons ----
        if struct_type == "Stack":
            if st.button("Push", use_container_width=True):
                struct.push(value)
                st.session_state.message = (
                    f"Stack.push({value}) → {get_big_o('Stack', 'push')}"
                )

            if st.button("Pop", use_container_width=True):
                try:
                    popped = struct.pop()
                    st.session_state.message = (
                        f"Stack.pop() = {popped} → {get_big_o('Stack', 'pop')}"
                    )
                except IndexError as e:
                    st.session_state.message = str(e)

            if st.button("Search", use_container_width=True):
                idx = struct.search(value)
                big_o = get_big_o("Stack", "search")
                if idx == -1:
                    st.session_state.message = f"{value} not found. Stack.search → {big_o}"
                else:
                    st.session_state.message = (
                        f"Found {value} at index {idx} (0 = top). "
                        f"Stack.search → {big_o}"
                    )

        # ---- Queue buttons ----
        elif struct_type == "Queue":
            if st.button("Enqueue", use_container_width=True):
                struct.enqueue(value)
                st.session_state.message = (
                    f"Queue.enqueue({value}) → {get_big_o('Queue', 'enqueue')}"
                )

            if st.button("Dequeue", use_container_width=True):
                try:
                    x = struct.dequeue()
                    st.session_state.message = (
                        f"Queue.dequeue() = {x} → {get_big_o('Queue', 'dequeue')}"
                    )
                except IndexError as e:
                    st.session_state.message = str(e)

            if st.button("Search", use_container_width=True):
                idx = struct.search(value)
                big_o = get_big_o("Queue", "search")
                if idx == -1:
                    st.session_state.message = f"{value} not found. Queue.search → {big_o}"
                else:
                    st.session_state.message = (
                        f"Found {value} at index {idx} (0 = front). "
                        f"Queue.search → {big_o}"
                    )

        # ---- LinkedList buttons ----
        else:  # LinkedList
            if st.button("Insert at head", use_container_width=True):
                struct.insert_head(value)
                st.session_state.message = (
                    f"LinkedList.insert_head({value}) → "
                    f"{get_big_o('LinkedList', 'insert_head')}"
                )

            if st.button("Append", use_container_width=True):
                struct.append(value)
                st.session_state.message = (
                    f"LinkedList.append({value}) → "
                    f"{get_big_o('LinkedList', 'append')}"
                )

            if st.button("Delete value", use_container_width=True):
                deleted = struct.delete_value(value)
                big_o = get_big_o("LinkedList", "delete_value")
                if deleted:
                    st.session_state.message = (
                        f"Deleted {value}. LinkedList.delete_value → {big_o}"
                    )
                else:
                    st.session_state.message = (
                        f"{value} not found. LinkedList.delete_value → {big_o}"
                    )

            if st.button("Search", use_container_width=True):
                idx = struct.search(value)
                big_o = get_big_o("LinkedList", "search")
                if idx == -1:
                    st.session_state.message = f"{value} not found. LinkedList.search → {big_o}"
                else:
                    st.session_state.message = (
                        f"Found {value} at index {idx}. "
                        f"LinkedList.search → {big_o}"
                    )

        st.markdown("---")
        st.subheader("Benchmark")

        # Default operation options based on structure
        if struct_type == "Stack":
            op = st.selectbox("Operation to benchmark", ["push", "pop", "search"])
        elif struct_type == "Queue":
            op = st.selectbox("Operation to benchmark", ["enqueue", "dequeue", "search"])
        else:
            op = st.selectbox(
                "Operation to benchmark",
                ["insert_head", "append", "delete_value", "search"],
            )

        sizes_str = st.text_input(
            "Input sizes (comma-separated)",
            value="100,500,1000,5000,10000",
            help="n values to test with",
        )
        reps = st.slider(
            "Repetitions per size (for averaging)",
            min_value=1,
            max_value=20,
            value=5,
        )

        run_bench = st.button("Run benchmark", use_container_width=True)

    # MAIN AREA
    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.subheader(f"{struct_type} contents")
        struct = get_current_struct()
        render_structure(struct_type, struct)

        st.write("Raw elements:", struct.to_list())

        if st.session_state.message:
            st.info(st.session_state.message)

    with col_right:
        render_complexity_table(struct_type)

    st.markdown("---")
    st.subheader("Performance comparison: predicted vs actual")

    if run_bench:
        try:
            size_list = [int(s.strip()) for s in sizes_str.split(",") if s.strip()]
            result = benchmark_operation(struct_type, op, size_list, repetitions=reps)
            fig = plot_results(result, struct_type, op)
            st.pyplot(fig)

            st.success(
                f"Benchmarked {struct_type}.{op} with sizes {size_list} – "
                f"theoretical {result['big_o']} vs actual runtime."
            )
        except Exception as e:
            st.error(f"Error during benchmark: {e}")

    # ============
    # ANALYSIS TEXT
    # ============
    with st.expander("1-page analysis: Data structure importance & selection criteria"):
        st.write(
            """
**Data Structures: Importance and Selection Criteria**

Fundamental data structures such as stacks, queues, and linked lists are the building blocks of efficient software systems. They determine how data is stored, accessed, and modified in memory, directly impacting both time and space complexity. Choosing the right data structure for a specific problem can be the difference between code that scales to millions of users and code that grinds to a halt as input size grows.

A **stack** is a Last-In, First-Out (LIFO) structure that supports constant-time `push` and `pop` operations. Stacks are ideal when we need to remember a history of states or operations and then unwind them in reverse order. Examples include function call stacks, undo/redo systems, and expression evaluation. In this project, the stack’s main operations run in *O(1)* time, while searches through the stack are *O(n)* because each element may need to be examined.

A **queue** is a First-In, First-Out (FIFO) structure that models real-world waiting lines. Enqueueing at the back and dequeuing from the front makes queues appropriate for scheduling, buffering, and breadth-first search in graphs. While the conceptual queue has *O(1)* operations, this simple list-based implementation demonstrates how poor design choices can degrade complexity: `enqueue` remains amortized *O(1)*, but `dequeue` using `pop(0)` becomes *O(n)* due to element shifting. This contrast highlights why understanding both abstract complexity and concrete implementation details is crucial.

A **linked list** stores elements in nodes connected by pointers, allowing efficient insertion or deletion at the head in *O(1)* time. However, accessing or searching for an element requires *O(n)* traversal from the head. Linked lists are useful when insertion and deletion patterns are more frequent than random access, such as in some memory allocators or when implementing higher-level data structures.

The complexity analyzer in this tool maps each operation to its Big-O notation and compares those predictions against measured execution times for different input sizes. The resulting charts visualize how theoretical growth rates such as *O(1)* and *O(n)* translate into real performance. While constants and implementation details affect raw timings, the trends in the plots confirm the value of asymptotic analysis: *O(1)* operations scale gently with input size, while *O(n)* operations grow linearly and quickly dominate runtime.

In practice, data structure selection depends on the pattern of operations: stacks for LIFO access, queues for FIFO scheduling, and linked lists when frequent insertions and deletions are required without fast random access. By combining visual demonstrations, a complexity prediction tool, and empirical benchmarking, this project shows not only how these structures work, but also why algorithmic complexity is a critical factor in designing robust, scalable software.
            """
        )


if __name__ == "__main__":
    main()
