# -*- coding: utf-8 -*-
"""
Created on Thu Jan 30 15:59:21 2025

@author: nepet
"""

# Functions 

# Task 1. 

def poly_to_string(p_list): # defines function, for a string representation of a list. 
    s = "" # creates a string to add values and signs such as +. 
    degree = 0 # starts at position 0 on list. 
    
    while degree < len(p_list): # compares length of list and position on list, to see if we should continue. 
        coeff = p_list[degree] # coeff is the value of a coefficient in the list. 

        if s != "": # when list isn't empty, run this following instructions. 
            if coeff < 0 : # when there is a negative value between two terms. 
                s += " - " # adds "-" inbetween terms, before negative term. 
                coeff = -coeff # makes the negative term positive, to remove "-" right before term in the string representation. 
            else: # if value of term isn't negative. 
                s += " + " # adds "+" between terms, in between terms. 
            
        if degree == 0: # when on first index position of list, run these instructions. 
            s += str(coeff) # just write the value of the term in the string.
        elif degree == 1: # when on second index position of list, run these instructions. 
            s += str(coeff) + "x" # when the value of the term isn't 0 or 1, write e.g. "2x". 
        else: 
            s += str(coeff) + "x^" + str(degree) # adds coefficient, x and a degree, equal to index position. e.g. 3x^5. 
        
        degree += 1 # goes to next index position on the list. 
    
    return s # returns the string representation of the polynominal.

# Task 2.a.

def drop_zeroes(x): 
    x = x.copy()
    while x and x[-1] == 0: # identifies the last position on list. 
           x.pop() # removes the last coefficient, if equal to zero. 
    return x


# Task 2.b.

def eq_poly(p_list, q_list):
    p_reduced = drop_zeroes(p_list) # uses the function from 2.a for removing zeroes in the end. 
    q_reduced = drop_zeroes(q_list)
    if p_reduced == q_reduced:
        return True # If the lists has the same value, "True" is printed. 
    else: 
        return False # If the lists hasn't the same value, "False" is printed. 

# Task 3. 


def eval_poly(p_list, x): # defines function, e.g. f(x) = 4 + 3x + x^4
    sum_result = 0 # creates a interger to add values to. 
    degree = 0 # starts at position 0 on list. # Keeps track of the degree and index position.  
    while degree < len(p_list): # compares length of list and position on list, to see if we should continue. 
        z = p_list[degree] # z is the value of a coefficient in the list. 
        sum_result += z * x**degree # the sum of the values of the terms is added to sum_results. 
        degree += 1 # iterates, goes to next index position on the list, which has a degree that is +1 higher. 
    return sum_result # return the value of the function.

# Task 4. 

# Negation. 4.a. 

def neg_poly(p_list):
    p_list = p_list.copy() # stored the original list, before negation. 
    i = 0 # starts at index position 0 on list. 
    while i < len(p_list): # the function will iterate as far as the length of the list. 
        r = p_list[i] # r is the value of a coefficient in the list. 
        r = -r # makes the negative term positive.
        p_list[i] = r # Replaces r to -r, at new p_list, on one index position at a time. 
        i += 1
    return p_list # The result is still a list, just with negative values. 

# Addition. 4.b. 

def add_poly(p_list, q_list):
    p_list = p_list.copy()
    q_list = q_list.copy()
    sum_list = []
    i = 0 # starts at index position 0 on list. 
    while len(p_list) < len(q_list): # If length of q_list is longer than p_list. 
        p_list.append(0) # Adds zeroes in end of p_list
    while len(p_list) > len(q_list): # If length of p_list is longer than q_list. 
        q_list.append(0) # Adds zeroes in end of q_list
    while i < max(len(p_list), len(q_list)):
        p = p_list[i] 
        q = q_list[i]
        sum_list.append(p + q)
        i += 1
    return sum_list

# Subtraction 4.c 

def sub_poly(p_list, q_list):
    p_list = p_list.copy()
    q_list = q_list.copy()
    sub_list = []
    degree = 0 # starts at index position 0 on list. 
    while len(p_list) < len(q_list): # if length of q_list is longer than p_list. 
        p_list.append(0) # adds zeroes in end of p_list
    while len(p_list) > len(q_list): # if length of p_list is longer than q_list. 
        q_list.append(0) # adds zeroes in end of q_list
    while degree < max(len(p_list), len(q_list)):
        p = p_list[degree]
        q = q_list[degree]
        sub_list.append(p + (-q))
        degree += 1
    return sub_list

# Task 5. 
# Modifies the above function for poly_to_string. 

def poly_to_string(p_list): # defines function, for a string representation of a list. 
    s = "" # creates a string to add values and signs. 
    degree = 0 # starts at position 0 on list. 
    while degree < len(p_list): # compares length of list and position on list, to see if we should continue. 
        coeff = p_list[degree] # coeff is the value of a coefficient in the list. 
        if coeff == 0: # when a coefficient on the list is equal to zero, don't type anything. 
            degree += 1 # goes to next index position on the list. 
            continue # instead of typing, continue with next coefficient. 
        
        if s != "": # when list isn't empty, run this following instructions. 
            if coeff < 0 : # when there is a negative value between two terms. 
                s += " - " # adds "-" inbetween terms, before negative term. 
                coeff = -coeff # makes the negative term positive, to remove "-" right before term in the string representation. 
            else: # if value of term isn't negative. 
                s += " + " # adds "+" between terms, in between terms. 
            
        if degree == 0: # when on first index position of list, run these instructions. 
            s += str(coeff) # just write the value of the term in the string.
        elif degree == 1: # when on second index position of list, run these instructions. 
            if coeff == 1: # we don't wan't "1x", so just type "x". 
                s += "x" # adds "x" to the string. 
            else: 
                s += str(coeff) + "x" # when the value of the term isn't 0 or 1, write e.g. "2x". 
        else: 
            if coeff == 1: # we don't want "1x^", so just type "x^". 
                s += "x^" + str(degree) # adds "x^degree, e.g. x^3. 
            else: # when the term isn't in index position 0 and 1, and the value of coefficient is bigger than 1.
                s += str(coeff) + "x^" + str(degree) # adds coefficient, x and a degree, equal to index position. e.g. 3x^5. 
        
        degree += 1 # goes to next index position on the list. 
    
    if s == "": # of the polynominal is equal to zero. 
        return "0" # return zero. 
    else: # when the polynominal isn't equal to zero. 
        return s # retur the string representation of the polynominal.

# Lists 

p = [2, 0, 1] # represents 2 + 1x^2
q = [-2, 1, 0, 1, 1] # represents -2 + 1x + x^3 + 1x^4
