o="welcome pyhton"
print(o[2])
print(o[3])
print(o[6])
print(o[1])
print(o[0])

p="hello world python"
print(p[0:5])
print(p[6:11])
print(p[12:19])
i="welcome kartik"
print(i[0:7])
print(i[8:14])
print(i[25:55])

a = "  hello12"
print(a.isalpha())
print(a.isalnum())

a = "hello ritu"
print(a.lstrip())
print(a.rstrip())
print(a.startswith(""))
print(a.endswith(""))
p="  this is python world"
print(p.isalpha())
print(p.isalnum())
print(p.lstrip())
print(p.rstrip())
print(p.startswith("  this"))
print(p.endswith("world"))
o="kartik"
print(o.rstrip())
print(o.isalpha())
print(o.isalnum())

print(o.startswith("a"))
b=" "
print(b.isspace())

a = "@".join("hello21")
print(a)
o="*".join("kartik")
print(o)
p="I LOVE PYTHON".split()
print(p)
p="this is my favourite pet"
a = p.partition("my")
print(a)
p="kartik is my friend"

print(p.split())
print(p.join("@"))

