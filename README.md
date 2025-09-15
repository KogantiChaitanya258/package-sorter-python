#  Package Sorter

This project implements a function for Thoughtful’s robotic automation factory that sorts packages into the correct stack (**STANDARD**, **SPECIAL**, or **REJECTED**) based on their **volume** and **mass**.

---

##  Problem Statement

The robotic arm must dispatch packages according to these rules:

- A package is **bulky** if:
  - Its **volume** (`Width × Height × Length`) ≥ **1,000,000 cm³**, or  
  - Any **dimension** (Width, Height, Length) ≥ **150 cm**  

- A package is **heavy** if:
  - Its **mass** ≥ **20 kg**  

- Dispatch stacks:
  - **STANDARD** → Packages that are neither bulky nor heavy  
  - **SPECIAL** → Packages that are either bulky or heavy  
  - **REJECTED** → Packages that are both bulky **and** heavy  

---

##  Implementation

The function signature is:

```python
def sort(width, height, length, mass) -> str:
    ...
