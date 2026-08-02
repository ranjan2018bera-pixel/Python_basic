"""#Split

data = "Hello World Good Morning"

res = data.split( )
print (res)

# Find1

data = "Vande Bharat"
res = data.find("B")
print (res)

#Find2@
data = "Vande Bharat"
res = data.find("B")
print (res)

#Find1
data = "Vande Bharat"
res = data.index("h")
print (res)

#Find2
data = "Vande Bharat"
res = data.index("F")
print (res)

#Find Index both in single code

data = "Good Day"

res = data.find ("D")
res1 = data.index ("o")

print (res, res1)

#Endswith1

data = "hello world"
res = data.startswith("wo")

print (res)

#Endswith2

data = "hello world"
res = data.startswith("he")

print (res)

#startwith1

data = "hello world"
res = data.startswith("he")

print (res)

#Count

data = "Hello World and Hello India and Hello Guyes and Hello Kolkta"

res = data.count("Hello")
print (res)

#IsAlpha

data = "HelloWorld"

res = data.isalpha ()
print (res)


#IsDegit

data = "1234 56"

res = data.isdigit ()
print (res)

#Isalnum

data = "Ranjan2@18Bera"

res = data.isalnum ()

print (res)

#Swapcase

data = "RanjanBera"
res = data.swapcase ()

print (res)

#Center

data = "HelloWorld"
res = data.center(20,"9")

print (res)

#Zfill

data = "HelloWorild"
res = data.zfill (21)

print (res)

#Format1

Name = "Aman"
Age = 43

print ("Myself {} and I am {} year old".format(Name,Age))"""

#Morder Formatting

Name = "Aman"
Age = 43

print (F"Myself {Name} and I am {Age} year old")
