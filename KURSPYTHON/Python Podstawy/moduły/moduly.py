#importujemy caly moduł foo(trzeba pisac foo.funkcja())
import foo


print("hello world")
foo.test("bar")
foo.test("heheszki")
foo.test("teolololo")
foo.apple("iphone")

#importujemy tylko daną funkcje modulu
from foo import test,apple
test_os("MacOs")
apple("trrooole")

#importujemy caly moduł foo(nie trzea pisac foo.funkcja())
from foo import *
test("helo")
apple("drzewo")