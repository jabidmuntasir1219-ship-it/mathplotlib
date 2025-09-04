import matplotlib.pyplot as plt
from sympy import symbols, Eq, solve, sympify
import numpy as np

def p(a):
    b, c = a 
    x, y = symbols('x y')
    lhs = sympify(b)
    rhs = sympify(c)
    eq = Eq(lhs, rhs)

    t = []  
    o = []  

    try:
        solu = solve(eq, y)
    except:
        print("Could not solve for y.")
        return


    for i in range(-100, 100):
        xv = i + 1
        for sol in solu:
            yv = sol.subs(x, xv)

            if yv.is_real and yv.is_finite:
                t.append(xv)
                o.append(float(yv))

    plt.figure(figsize=(8, 8))
    plt.xlim(-50, 50)
    plt.ylim(-50, 50)
    plt.axhline(0, color='black', linewidth=0.5)
    plt.axvline(0, color='black', linewidth=0.5)
    plt.plot(t, o, marker='o', linestyle='-', color='b', label='Equation')

    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    plt.title('Graph of the Equation')
    plt.legend()
    plt.grid(True)
    plt.savefig('plot.png')


