# 1.1 The Python Memory Model: Introduction

在深入学习更复杂的 Python 编程知识之前，我们需要理解一个非常核心的概念——Python 是如何在内存中表示和操作数据的。这一点对于写出正确、高效的代码至关重要。
在学习它之前，我们要复习一个知识点：Python编程语言是如何表达具体数据的。

## 什么是对象（Object）

在 Python编程项目 中，所有数据都存储在对象中。对象拥有三个基本属性：**id**, **type** 和**value**。

**id**：它是对象的唯一标识符，也就是说，一个对象对应着唯一一个id。通过这个id就能明确到底是指的哪一个对象。
它通常是对象的内存地址（但不是说id就必须是对象的内存地址），唯一性才是id这个属性的关键。 
使用`id()`内置函数去看看各个对象的id是什么吧
```python
>>> id(3)
1635361280
>>> id('words')
4297547872
```
**type**： 用`type()`内置函数看看各个对象的type都是什么吧
```python
>>> type(3)
<class 'int'>
>>> type('words')
<class 'str'>
```
对象的**type**这个属性，它决定了可以该对象可以被执行哪些操作。 从下面的例子可以说明：哪怕**value**是一样的，但是因为**type**不一样，这也是不同的**对象（Object）**。
它们面对同样的操作符`+`，却执行了不同的功能。
```python
>>> 2 + 3
5 q1
>>> '2' + '3'
'23'
```
**value**：这个很好理解，就是对象存储的数据值

## 什么是变量（Variable）

那么问题来了，在Python中我们所提到的变量是什么？**变量**是**对象**吗？

答案：在Python中，**变量（Variable）**不是**对象（Object）**，变量并不实际存储数据；它存储的是一个指向存储数据的对象的**id**。
记住了，变量本身并不是对象，它只存储了一个指向对象的id。 看下面的例子。

```python
>>> x = 3
>>> x
3
>>> type(x)
<class 'int'>
>>> id(x)
1635361280

>>> word = 'bonjour'
>>> type(word)
<class 'str'>
>>> id(word)
4385008808
```

<!-- Diane: We are not being clear here about the distinction between the expression
and the object / "piece of data".  Also, should we discuss how evaluating an expression
causes an object containing its value to be created?
Dan: I'd vote for keeping it as-is and moving quickly past this point. We can be more precise but it might be unnecessarily detailed.
-->
## 通过内存状态深入理解 对象VS变量
上面一段代码执行后的内存状态是这样的：

```![image](C:\Users\LSZ\Desktop\cu_project\cursor1 - 20250829\images\Variables-crop.png)
{image} ../images/Variables-crop.jpg
:alt: 'There are two variables, x and word. Each is a container holding just one thing: the id of an object. x contains the id of an int object, and that int object is a container holding the value 3. word contains the id of a str object, and that str object is a container holding the value `bonjour`.'
:width: 250px
:align: center
```

这张图右侧展示的大方框表示一个**对象**，左上角和右上角的小方框分别写入其`id`和`type`，下面主体写入其`value`。这里的id，用简化的数字代替冗长的地址码。同时，这张图左侧展示的小方框代表一个**变量**。

我们注意看：左侧变量x的框中，并不是3，而是一个id92；变量word也是一样的状态。也就是说，变量并不是存储了一个对象的value,而是**引用**了一个对象的id。也就是说，当我们想要重新分配一个变量时，实际是为这个变量重新分配了一个id。这个id用于一对一地定位一个对象，因为指向的地址改变了，从而改变了指向的对象，那value自然地改变为当前对象的value。

从下面的例子深入理解一下，上面讲的内容：
```python
>>> cat = 'Gilbert'
>>> id(cat)
4348845448
>>> cat = 'Chairman Meow'
>>> id(cat)
4355636784
```
通过这个机制，变量不仅可以变更value，变更type也是符合语法的：
```python
>>> word = 'adieu'
>>> type(word)
<class 'str'>
>>> word = 42
>>> type(word)
<class 'int'>
```
我们往往是能够写很复杂的代码，但极少详细思考过 Python 在执行语句的背后所做的内存操作。

## 赋值语句的内存理解

### 不可变数据类型

Python中的一些数据类型（例如，整数、字符串和布尔值）是不可变的，这意味着存储在该类型对象中的值无法改变。

例如，假设我们有以下代码
```python
>>> prof = 'Diane'
>>> id(prof)
4405312456
>>> prof = prof + ' Horton'
>>> prof
'Diane Horton'
>>> # The old str object couldn't change, so Python made a new
>>> # str object for the variable prof to refer to.  Since it's
>>> # a new object, it has a different id.
>>> id(prof)
4405308016
```

这些操作并没有改变存储在对象中的值，我们也没有能力改变，因为字符串是不可变的。发生改变的，是*prof*所指向的内容，可以看下面的内存状态图。我在不可变对象周围画一个双框的边框。这个双线的边框表示你无法进去并改变任何东西：

```{image} images/Immutable-type-crop.jpg
:alt: Immutable types
:width: 250px
:align: center
```
请注意，在上面的示例中，我们是重新分配了变量`prof`---也就是说，我们让它指向一个新的`str`对象。
因此，即使字符串是不可变的，也看似改变了字符串变量`prof`的值。但其实，字符串对象本质是不可变的，也并没有真的改变字符串对象的value。

### 可变数据类型

Python 中还有另一类数据结构，那就是卡便数据类型，包括列表、字典和用户定义的类。让我们用一个列表看看什么叫做可变数据类型：
```python
>>> x = [1, 2, 3]
>>> x
[1, 2, 3]
>>> type(x)
<class 'list'>
>>> id(x)
50706312
```
下面，我们对 x 执行两个变异操作，并检查它的 id 是否没有改变。请注意，即使改变列表的大小也不会改变它的 id！
```python
>>> x[0] = 1000000
>>> x
[1000000, 2, 3]
>>> id(x)
50706312
>>> x.extend([10, 20, 30])
>>> x
[1000000, 2, 3, 10, 20, 30]
>>> id(x)
50706312
```
以下是内存中的情况：
```{image} images/Mutable-type-crop.jpg
:alt: mutable types
:width: 600px
:align: center
```
代码 `x[0] = 1000000` 和 `x.extend([10, 20, 30])` 修改了 x 所引用的列表对象的值。我们说这些代码会变异`x`所引用的对象。
（它们还导致创建四个新的`int`类型的对象。）

## 别名：多个变量对应同一个对象
当两个变量引用同一个对象时，我们称这两个变量是彼此的别名。请考虑以下 Python 代码：
When two variables refer to the same object,
we say that the variables are **aliases** of each other.[^3]

Consider the following Python code:

```python
>>> x = [1, 2, 3]
>>> y = [1, 2, 3]
>>> z = x
```
x 和 z 是别名，因为它们都引用同一个对象。因此，它们具有相同的 id。
你应该将赋值语句 z = x 理解为“让 z 引用 x 所引用的对象”。
这样做之后，它们就有了相同的 id。

`x` and `z` are aliases, as they both reference the same object.
As a result, they have the same id.
You should think of the assignment statement `z = x` as saying
"make `z` refer to the object that `x` refers to."
After doing so, they have the same id.

```python
>>> id(x)
4401298824
>>> id(z)
4401298824
```
相比之下，x和y不是别名。它们各自指向一个值为[1, 2, 3]的列表对象，但它们是两个不同的列表对象，分别存储在你计算机的内存中。这又反映在它们不同的id上。
In contrast, `x` and `y` are not aliases.
They each refer to a list object with `[1, 2, 3]` as its value,
but they are two different list objects, stored separately in your computer's memory.
This is again reflected in their different ids.

```python
>>> id(x)
4401298824
>>> id(y)
4404546056
```
代码执行后内存的状态如下
Here is the state of memory after the code executes:

```{image} images/Aliasing-crop.jpg
:alt: Aliasing example. There are two different list objects. They have identical contents, but are distinct objects, each with their own id. There are three variables, x, y, and z. x and z both contain the same id, the id of one of the list objects. y contains the id of the other list object.
:width: 400px
:align: center
```


## 你是不是觉得自己看明白了？那给你出一道题。
别名常常是初学者困惑的来源，因为它允许 "远程操作": 在没有明确提及变量的情况下修改变量的值。这里有一个例子：
Aliasing is often a source of confusion for beginners,
because it allows "action at a distance":
the modification of a variable's value
without explicitly mentioning that variable.
Here's an example:

```python
>>> x = [1, 2, 3]
>>> z = x
>>> z[0] = -999
>>> x   # What is the value?
```
第三行改变了 z 的值。但在没有提到 x 的情况下，它也改变了 x 的值！我们称之为副作用。
The third line mutates the value of `z`.
But without ever mentioning `x`, it also mutates the value of `x`!
We call this a **side effect**.

Imprecise language can lead us into misunderstanding the code.
We said above that
"the third line mutates the value of `z`".
To be more precise,
the third line mutates the object that `z` refers to.
Of course we can also say that it mutates the object that `x` refers to---they are
the same object!
A clear diagram like this can really help:

```{image} images/Alias-mutate-crop.jpg
:alt: aliasing and mutation
:width: 350px
:align: center
```

The key thing to notice about this example is that
just by looking at the third line of code, `z[0] = -999`,
you can't tell that `x` has changed;
you need to know that on a previous line, `z` was made an alias of `x`.
This is why you have to be careful when aliasing occurs.

Contrast the previous code with this:

```python
>>> x = [1, 2, 3]
>>> y = [1, 2, 3]
>>> y[0] = -999
>>> x   # What is the value?
```

Can you predict the value of `x` on the last line?
Here, the third line mutates the object that `y` refers to,
but because it is not the same object that `x` refers to,
we still see `[1, 2, 3]` if we evaluate `x`.
Here's the state of memory after these lines execute:

```{image} images/Copy-mutate-crop.jpg
:alt: Aliasing and mutation
:width: 350px
:align: center
```


Aliasing also exists for immutable data types, but in this case there is never any "action at a distance", precisely because immutable values can never change.
For example, a tuple is an ordered sequence like a list, but it is immutable.
In the example below, `x` and `z` are aliases of a tuple object;
but it is impossible to create a side effect on `x` by mutating the object that `z` refers to,
since we can't mutate tuples at all.

```python
>>> x = (1, 2, 3)
>>> z = x
>>> z[0] = -999
Traceback (most recent call last):
  File "<input>", line 1, in <module>
TypeError: 'tuple' object does not support item assignment
```


### Changing a reference is not the same as mutating a value

What if we did this instead?

```python
>>> x = (1, 2, 3)
>>> z = x
>>> z = (1, 2, 3, 40)
>>> x   # What is the value?
```

Again, we have made `x` and `z` refer to the same object.
So when we change `z` on the third line, does `x` also change?
This time, the answer is an emphatic **no**,
and it is because of the kind of change we make on the third line.
Instead of mutating the object that `z` refers to,
we make `z` refer to a new object.
This obviously can have no effect on the object that `x` refers to
(or *any* object).
Even if we switched the example from using immutable tuples
to using mutable lists, `x` would be unchanged.

In general,
a statement of the form `my_var = _____`
**never mutates** the object that `my_var` refers to;
all it can ever do is set `my_var` to refer to a different object.
Keep this rule in mind when you're writing your own code,
as it's often easy to confuse mutating values with changing references.


### Making a copy to avoid side effects

Sometimes it makes sense to make a copy of a data structure
so that changes can be made to it without any side effect on the original.
Keep in mind, though, that this consumes both space and time resources, and is often unnecessary.


## Two types of equality

Let's look one more time at this code:

```python
>>> x = [1, 2, 3]
>>> y = [1, 2, 3]
>>> z = x
>>> id(x)
4401298824
>>> id(y)
4404546056
>>> id(z)
4401298824
```

What if we wanted to see whether `x` and `y`, for instance, were the same?
Well, we'd need to define precisely what we mean by "the same."
We can use the `==` operator
to compare the *values* stored in the objects they reference.
This is called **value equality**.

```python
>>> x == y
True
>>> x == z
True
```

Or, we can use the `is` operator to compare the *ids* of the objects they reference.
With `is`,
we are asking whether two variables reference the exact same object.
This is called **identity equality**.

```python
>>> x is y
False
>>> x is z
True
```

All built-in types have an implementation for `==` so that we can check for value equality;
we'll later see how to define `==` for our own classes.

### A shortcut with immutable objects

Because ints are immutable,
there isn't much point in Python creating a separate int object every time your variable needs to refer to, say, 0.
They can all refer to the very same object and no harm can be done since the object can never change.
This explains the following code:

```python
>>> x = 43
>>> y = 43
>>> z = x
>>> # Of course we see that all three variables have value
>>> # equality. They all reference an int object containing
>>> # 43.  Whether or not they are the same int object is
>>> # irrelevant to "==".
>>> x == y
True
>>> x == z
True
>>> # But "is" checks identity equality.  We wouldn't have
>>> # expected x and y to reference the same int object.
>>> # But now we know that Python feels free to take a
>>> # short-cut and not create a second int object holding
>>> # the value 43, and in this case it did:
>>> x is y
True
>>> x is z
True
>>> # We can confirm that x and y have the same id:
>>> id(x)
4331557184
>>> id(y)
4331557184
```

Python can take this short-cut with any value of any immutable type.
For example, here we can observe the short-cut with strings:

```python
>>> x = 'foo'
>>> y = 'foo'
>>> x is y
True
```

But in this example, Python *doesn't* take the short-cut:

```python
>>> x = "ice cream"
>>> y = "ice cream"
>>> x is y
False
```

It turns out that when Python does and doesn't take the short-cut is quite complex,
and it could even change from one version of Python to the next.
But it makes no difference to our code's behaviour;
the only reason we need to be aware of it is so that we are not surprised
when we see that two variables unexpectedly have identity equality.

## Some Python basics that interact with the memory model

### Lists

#### Mutating and non-mutating list methods

Lots of list methods, such as `count` and `index` return a value and do not mutate the list they are called on.

```python
>>> lst = [9, 0, 5, 8, 9, 1]
>>> id(lst)
140623854885120
>>> lst.count(9)
2
>>> lst.index(8)
3
>>> id(lst)  # lst is still referencing the same list object.
140623854885120
>>> lst
[9, 0, 5, 8, 9, 1]  # And the contents of that object are unchanged.
```

Calls to these methods are easy to trace in the memory model, since nothing is mutated.
Other list methods, such as `insert` do mutate the list they are called on.

```python
>>> lst.insert(3, 999)
>>> id(lst)
140623854885120  # lst still references that same list object.
>>> lst
[9, 0, 5, 999, 8, 9, 1]  # But the contents of it have been changed.

```

To trace calls to mutating methods using the memory model, we simply have to change what's inside the list object.

#### Append vs extend

By now you know list methods `append` and `extend`.
They are similar in that they mutate a list by putting another list into it;
but they create two different structures.
With `extend`, the individual elements of the new list are added, one by one, to the original list.


```python
>>> new_list = [4, 1, 6]
>>> id(new_list)
140623854891392
>>> lst.extend(new_list)
>>> id(lst)
140623854885120  # lst still references the same list object.
>>> lst
[9, 0, 5, 999, 8, 9, 1, 4, 1, 6]  # But we have mutated it.
>>> id(new_list) # new_list, of course, references the same object as before.
140623854891392
>>> new_list # And it is unchanged.
[4, 1, 6]

```

We extended `lst` with another list of length 3, so the length of `lst` went up by 3.
`append` is different: it adds the new list to the original list as a single new item.

```python
>>> another_list = [5, 10]
>>> id(another_list)
140623854919040
>>> lst.append(another_list)
>>> id(lst)
140623854885120
>>> lst
[9, 0, 5, 999, 8, 9, 1, 4, 1, 6, [5, 10]]
```

Even though we appended a list of length 2, the length of `lst` only went up by 1
because we put that entire new list inside `lst.`

This may feel quite basic.
Can you use your understanding of these methods to fill in the missing output here?

```python
>>> lst1 = [1, [2, 3], 4]
>>> lst2 = [5, [6, 7, 7]]
>>> lst1.extend(lst2)
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7]]
>>> lst2.append(10)
>>> lst2
[5, [6, 7, 7], 10]
>>> lst1


>>> lst2[0] = 15
>>> lst2
[15, [6, 7, 7], 10]
>>> lst1


>>> lst2[1].append(100)
>>> lst2
[15, [6, 7, 7, 100], 10]
>>> lst1


>>> lst1.append(99)
>>> lst1


>>> lst2


>>> lst1[3] = 25
>>> lst1


>>> lst2


>>> lst1[4][1] = 1001
>>> lst1


>>> lst2


```
Run the code in the Python shell to see if your predictions are correct.


<!-- Answers:
```python
>>> lst1 = [1, [2, 3], 4]
>>> lst2 = [5, [6, 7, 7]]
>>> lst1.extend(lst2)
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7]]
>>> lst2.append(10)
>>> lst2
[5, [6, 7, 7], 10]
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7]]  # Unchanged
>>> lst2[0] = 15
>>> lst2
[15, [6, 7, 7], 10]
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7]]  # Unchanged
>>> lst2[1].append(100)
>>> lst2
[15, [6, 7, 7, 100], 10]
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7, 100]]  # Changed
>>> lst1.append(99)
>>> lst1
[1, [2, 3], 4, 5, [6, 7, 7, 100], 99]
>>> lst2
[15, [6, 7, 7, 100], 10]  # Unchanged
>>> lst1[3] = 25
>>> lst1
[1, [2, 3], 4, 25, [6, 7, 7, 100], 99]
>>> lst2
[15, [6, 7, 7, 100], 10]  # Unchanged
>>> lst1[4][1] = 1001
>>> lst1
[1, [2, 3], 4, 25, [6, 1001, 7, 100], 99]
>>> lst2
[15, [6, 1001, 7, 100], 10]  # Changed
```
-->

#### Under the hood of append and extend

If this exercise raises questions for you, great!
We have glossed over a crucial detail, without which we can't
reliably predict what our code will do as we continue to use these mutated lists:
Does `extend` put
the ids of the elements of `lst2` into `lst1`, or does it make copies of these elements?
The answer is that it does *not* make copies;
instead it puts the ids of the elements of `lst2` into `lst1`, which creates aliasing.
If the aliased objects are mutable, as you know, this allows side effects to happen.

Here's a smaller example of `extend`:

```python
>>> stuff = [10, 20]
>>> new_stuff = [30, [40, 50]]
>>> stuff.extend(new_stuff)
>>> stuff
[10, 20, 30, [40, 50]]
```

This is what's going on in memory when we run this code:

```{image} images/Extend-crop.jpg
:alt: A memory model diagram showing stuff and new_stuff as they are initially, and then in orange showing the effect of extend.
:align: center
```

The ids inside the elements of `new_stuff`, id3 and id102, are added to the end of `stuff`, creating aliasing.
Here is the same example, but using `append` instead:

```python
>>> stuff = [10, 20]
>>> new_stuff = [30, [40, 50]]
>>> stuff.append(new_stuff)
>>> stuff
[10, 20, [30, [40, 50]]]
```

And here is the corresponding memory model diagram:

```{image} images/Append-crop.jpg
:alt: A memory model diagram showing stuff and new_stuff as they are initially, and then in orange showing the effect of append.
:align: center
```

Notice that, this time, the id of the list `new_stuff` itself, id101, is added to the end of `stuff`.
This also creates aliasing.

Now that you have a clear picture of what exactly `append` and `extend` do, go back and predict again the output of the slightly more complex code above with `lst1` and `lst2`.

#### What about list operators?

The operator `+` can be applied to two lists.
It does not mutate either list.
Instead, it creates a new list containing all the elements of each operand.

For example, this code:

```python
>>> stuff = [10, 20]
>>> new_stuff = [30, [40, 50]]
>>> result = stuff + new_stuff
>>> result
[10, 20, 30, [40, 50]]
```

yields this memory model:

```{image} images/Plus-crop.jpg
:alt: A memory model diagram showing what happens when we apply the plus operator to stuff and new_stuff.
:align: center
```

This explains why some of the following mutations to `stuff` and `new_stuff` have no effect on `result`,
but others do.

```python
>>> new_stuff[1].append(99)
>>> new_stuff
[30, [40, 50, 99]]
>>> result
[10, 20, 30, [40, 50, 99]]
>>> stuff[1] = 1111
>>> result
[10, 20, 30, [40, 50, 99]]
>>> stuff.append(2222)
>>> result
[10, 20, 30, [40, 50, 99]]
>>> new_stuff.append(3333)
>>> result
[10, 20, 30, [40, 50, 99]]
>>> new_stuff[1] = 3333
>>> result
[10, 20, 30, [40, 50, 99]]
```

Another list operator we use a lot is `:` for slicing.
Slicing always creates a new list, containing the selected elements of the list it was applied to.

For example, this code:

```python
>>> junk = [[1, 2], 3, [4, 5]]
>>> result = junk[1:]
>>> result
[3, [4, 5]]
```

yields this memory model:

```{image} images/Slice-crop.jpg
:alt: A memory model diagram showing what happens when we slice the list called junk.
:align: center
```

Try writing your own code that mutates `junk` in different ways to see which of them have an effect on `result`.
Can you predict the outcome accurately?


### For loops

You've written many for-loops that iterate over lists.  Here's a simple one:

```python
>>> nums = [5, 9, 2, 1, 4]
>>> sum = 0
>>> for item in nums:
...     sum = sum + item
...
>>> print (sum)
21
```

Something is going on that is not apparent from the code:
a new variable, `item`, is created and, on each iteration,
it is assigned to refer to the next element of the list.
It is as if we'd written:

```python
>>> nums = [5, 9, 2, 1, 4]
>>> sum = 0
>>> item = nums[0]
>>> sum = sum + item
>>> item = nums[1]
>>> sum = sum + item
>>> item = nums[2]
>>> sum = sum + item
>>> item = nums[3]
>>> sum = sum + item
>>> item = nums[4]
>>> sum = sum + item
>>> print(sum)
21
```

This may not seem important, but consider a list of mutable objects (rather than the immutable ints in our list above).
Each time we assign `item` to refer to one of them, we have aliasing.
Understanding this aliasing, and being aware of the mutability or imutability of our list elements,
will allow you to explain why some loops work and some don't -- and, preferably, to always write loops that work!

[^1]: We'll see later in the course that most of Python's operators are actually implemented using functions.
[^2]: This is different from many other languages, such as Java and C, where every variable has a type.
[^3]: My dictionary says that the word "alias" is used when a person is also known under a different name.
    For example, we might say "Eric Blair, alias George Orwell."
    We have two names for the same thing, in this case a person.