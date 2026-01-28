fn = open("Sample_File.txt",'r')

print(fn.read(10))
fn.close()

fn = open("Sample_File.txt",'r')
print(fn.readline())
fn.close()

fn = open("Sample_File.txt",'r')
print(fn.readline())
print(fn.readline())
print(fn.readline())
print(fn.readline())
fn.close()
fn = open("Sample_File.txt", 'r')
for x in fn:
    print(x)
fn.close()