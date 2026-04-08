# 🧮 Diagonalizable Matrix Checker (Python)

This project is a Python-based tool that determines whether a given square matrix is **diagonalizable** using concepts from linear algebra such as eigenvalues and eigenvectors.

---

## 🚀 Features

* Takes user input for an **n × n matrix**
* Computes **eigenvalues** and **eigenvectors** using NumPy
* Calculates:

  * **Algebraic Multiplicity (AM)**
  * **Geometric Multiplicity (GM)**
* Checks whether the matrix is **diagonalizable**
* Displays matrix decomposition:
  [ A = P D P^{-1} ]

---

## 🛠️ Technologies Used

* **Python**
* **NumPy** → for numerical computations
* **SymPy** → for null space (geometric multiplicity)

---

## 📥 Installation

Make sure you have Python installed, then install dependencies:

```bash
pip install numpy sympy
```

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/rohit1909200-commits/Check-Of-Diagonalizable-Matrix.git
```

2. Navigate to the project folder:

```bash
cd Check-Of-Diagonalizable-Matrix
```

3. Run the script:

```bash
python your_script_name.py
```

---

## 🧠 How It Works

### Step 1: Input Matrix

* User enters the size of the matrix
* Inputs elements row by row

### Step 2: Eigenvalues & Eigenvectors

* Uses `numpy.linalg.eig()`

### Step 3: Algebraic Multiplicity (AM)

* Counts how many times each eigenvalue appears

### Step 4: Geometric Multiplicity (GM)

* Uses `sympy.Matrix.nullspace()` to compute eigenvectors

### Step 5: Diagonalizability Check

A matrix is diagonalizable if:

> Algebraic Multiplicity = Geometric Multiplicity for all eigenvalues

---

## 📌 Example

Input:

```
Enter the order of the square matrix: 2
Enter elements:
1 0
0 2
```

Output:

```
The matrix is diagonalizable
```

---

## ⚠️ Notes

* Eigenvalues are rounded to avoid floating-point precision issues
* Works best with integer matrices
* Complex eigenvalues may require careful handling

---

## 📈 Future Improvements

* Add GUI (Tkinter / PyQt)
* Support file input
* Improve handling of floating-point errors
* Add visualization of matrices

---

## 👨‍💻 Author

**Rohit Murari**

---

## ⭐ If you like this project

Give it a star on GitHub ⭐
