#!/usr/bin/env python
# coding: utf-8

# PORTFOLIO 6 of Alexa Angela L. Cantes, BSChE 1A Student 

# In[1]:


# Lists

# Spelling chemical engineering terms using periodic table of elements' symbols
# List of some periodic table of element' symbols
elements = ["H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne","Na", "Mg", "Al", "Si", "P", "S", "Cl", "Ar", "K", "Ca", "Fe", "Cu", "Zn", "Ag", "Sn", "I"]

print("Periodic Table of Elements Collection.")
print("Total Elements Available:", len(elements))


# In[4]:


# List of ChE-related terms that can be formed using the available periodic table of elements' symbols.

che_words = ["SiLiCa",     # Silicon + Lithium + Calcium 
             "CoRe",       # Cobalt + Rhenium
             "NaNo",       # Sodium + Nobelium
             "CuBe",       # Copper + Beryllium
             "CHe",        # C + He 
            ]

print("ChE Words List:")
print(che_words) 


# In[5]:


# Sorting the list alphabetically
che_words.sort()

print("Sorted ChE Words:")
print(che_words)


# In[16]:


for word in che_words:
    print("Checking:", word)

print("Done checking list.")


# In[9]:


index = 0

while index < len(che_words):
    print("Item at index", index, ":", che_words[index])
    index = index + 1


# In[13]:


print("Total Words:", len(che_words))
print("Alphabetically First:", min(che_words))
print("Alphabetically Last:", max(che_words))


# In[18]:


# Indexing and Slicing
program = "Chemical Engineering"

print("Program:", program)

print("First letter:", program[0])

print("First 8 letters:", program[:8])

print("Last 5 letters:", program[-11:])


# In[15]:


subjects = "AnaChem Physics Programming Calculus"

words = subjects.split()

print("Subjects:")
print(words)

print("Number of Subjects:", len(words))


# Thank you. 
