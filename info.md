everything that we are going to do

with the comprehensions can be done

with the loops as well.

Comprehensions are just a stylized

way of writing Python code.

So if we can do all of these

things, why we are using

comprehensions because sometimes

they make our life little

easier, they are a shorter way

of writing the code and

sometimes they feel like writing

just English statement and one

statement can do the whole job.

Yes, it can be done with the loops

as well, but this is more

stylized way so more people

in the production actually uses it.

And if you really want to master

the comprehensions in Python,

you have to Var this section, you

have to go through with this.

I have made sure that I keep

the videos bite sized so that

you can actually learn and focus on

just one task or one comprehension

at the one time.

There are multiple of them which

we are going to talk about then.

The second most important part about

the comprehension is that people

don't like it in the very first go.

There are only handful of people

who actually appreciate

the importance and the syntax

of comprehensions in the first go.

Most of people who want to learn

Python, they just learn till

the loops and functions and say I

want to skip the comprehensions.

Not really.

For me it's little difficult.

I agree it is little

difficult, but you have

to go through with this.

This is really important

part and you're going to see

so many production code

with the comprehension.

But the most important question,

what is comprehension?

So for this we will do this entire

video with just the comprehensions.

I'm going to write some keywords

will help you to understand

this and all the syntax.

And from the later on video,

the next video onwards, we are going

to study them one by one.

So what are comprehensions?

A very good question that you have

asked since you are in this section.

So comprehensions are a way of,

are a concise way of creating lists,

sets, dictionaries or generators in

Python using a single line of code.

Your entire focus should be

on using a single line of code.

So yes, just like the loops, we

don't keep on creating this,

we just write a simple one line

and it can do a lot of logical

things for you as well.

So the big question that we have is

where, they, where are they used?

I'll write that patiently

where they are used in real Life.

And yes, that's a good question.

So where they are used

in the real life, are they even

used in the real life?

And the answer is yes, very much.

They are used quite a lot.

The most common place that

where you're going to see is

through filtering the items.

So filter item.

This is where you're going

to see them being used.

What items you want to filter.

Maybe you want to pick all

the hot teas from a menu.

Maybe you want to pick all

the iced T from the menu.

So in that filtering you can do

the job in just one line and you

can also see them in transforming

some of the objects as well.

So transform what kind

of transforming the item?

You might want to say I want

to convert all the pricing

from INR to USD.

I can do that all in one line

using the comprehensions.

There are more things.

Maybe I want to create a new,

create a new collection.

I can do that in variety

of ways, but maybe I want to map

the tea names to the pricing.

So I want to make a fresh

collection out of it.

So in that case, yes,

comprehensions are super useful.

And another thing is sometimes you

want to flatten nested structure.

So maybe there is you want to extract

the ingredients out of a T recipe.

It's nested quite a lot

in the objects and dictionaries

and key value pairs.

So if you want to flatten a nested

structure they can be used.

So again, these are some

of the common out of top

of the head examples that I

could have figured out.

But I'm pretty sure there

are hundreds of other.

But this gives you a clear picture

that yes, actually if I go

ahead and use them in the real life

they will actually make sense.

So look at this.

We have drawn a pretty good

diagram of them as well.

So this is the most common one.

So if they have this one and we

can do the same task with

the loops as well, what purpose

they might serve do they serve?

And that's also a good question

that if we know them like this, what

purpose they actually serve?

The most important purpose, that

you're going to see it everywhere.

It's actually a cleaner code.

I would not say easiest of the code

to understand, but comparatively

to the loops and other things

it's rather cleaner and in some

of the cases actually faster.

So faster execution is also the way

you use less memory.

You can do all of the things.

It's a functional style code as well.

But I would give these two things

most of the important parts.

First of all It's a cleaner code.

Not the easiest one

to understand, but it's cleaner one.

Once you get in the habit,

you'll realize, this one

is actually much better.

And final and last thing that

I would like to discuss is,

the types of comprehensions.

What are the type of comprehensions

that wrote a bad spelling?

So what are the types of,

comprehensions that we have?

Great question you might have asked.

Actually we have a few of them.

Some of them you have already

seen not the comprehensions

but the data structure types.

So I'll just list them.

The first one is the list.

The second one that we have is set.

Remember we saw the set.

Yeah, we discussed the math

part of it as well.

The next one is dictionary

and the last one

is actually generator.

You might be asking what

is this generator?

We haven't studied them.

Yes, you are correct.

It's not a data type.

It's a whole new structure in itself.

We'll study about them.

So the first one is list.

The second one is set.

The third one is dictionary.

And the last one is generator,

which is very interesting.

Again, we'll spend some good amount

of time in the generator as well.

First we'll see a brief look

in here, then we'll go through

with them in the detail.

So in the next video we'll

directly pick up the list

comprehension and we'll see that,

okay, this is how the list

comprehension looks like.

The basic structure will first study

the theory part of it and then

we'll go into the code part of it.

It will be fun.

Don't you worry.

You will get enough of,

the confidence that.

Okay, now I can write this within

just one example, you'll find

immense confidence that I

can write the comprehensions.


_____
All right, going with

the chapter one, let me take

you directly on the screen.

And first of all, let's go

ahead and clean everything up.

We don't want any files opened

up or anything like that.

So we'll start with the 07.

And, I can now go

ahead and delete this.

We don't need this.

I just shadcn this file

with you already.

Let's create a new folder.

Let's call this one as 07.

And that will be comprehensions.

There we go.

Now, in this, let's go ahead

and start with the very first one,

which is the list comprehension.

So what is this list comprehension?

How does it work?

So the list comprehension, let's

go ahead and write that,

because that would be easier for me.

There we go.

First of all, let's

understand the syntax.

That's the most important part.

So the syntax looks

something like this.

We have the square brackets.

So we go ahead and put

up the square brackets.

Then you simply go ahead

and write your expression here,

whatever you want to do.

I'll show you what expression

and all of this means.

And then you simply go

ahead and put a loop.

Yes, I know I told you

that we will be using.

We'll not be using the loop.

We can do it.

But actually the loop is being used.

Just look at the syntax.

You will get this.

So for item in items, and I hope you

got the syntax, items is an array.

Item is an individual item of that.

Rather, it would be correct

to write it as iterable.

Iterable.

So that I can iterate over it.

And then you simply

write if condition.

And you might be thinking, all

right, all right, I was there

with you, but now I'm not with you.

What is all of this?

That's why I say sometimes

the practicals are much more easier.

So expression for item in iteratable.

Iterable.

If condition.

I know, I know, you lost me

there, but let me walk you

through with an example.

The practical examples

are much easier.

Call this one as 01 and call

this one as list, compre py.

All right, let's go with this.

Let's just say we have a menu.

Let's go with the real example.

We have a menu, all right?

This is your menu, which

is a list in itself.

And if you remember, list actually

can be written in just one line.

Or you can hit an enter and can

write a list like this.

This is much easier

to read, actually.

So we just have some of the masala

chai, and then separated

by comma, we can have another chai

this one is iced lemon, T.

Then we have another one which is

green T or chai,

whichever you want to have.

Another one we have is going

to be iced peach T.

And we have one last one which is

maybe ginger T or ginger chai,

whichever you want to call it.

That's totally okay.

So this is our menu.

This is our list.

Now, I want to bring all

the iced T out of it.

So how can I do this?

Pretty easy way.

You can loop through the values

and look for the character

that it should have iced,

in that particular T.

And then I'll filter them out.

But the easiest way is

with the comprehension.

Now let's go through with the syntax.

So we have the square brackets.

All right, I understand

square brackets.

That's easy for me.

Now then I go ahead and say that,

hey, this is expression for items.

So what is this expression?

Expression means

it's not going to be.

It's going to be evaluated in

a moment, but it will get the value.

So I'll just call this as, tea.

All right, tea for a moment.

We can call this simply a variable.

Okay, Acceptable.

Let's go ahead and call this

one as for tea in menu.

This is also acceptable that.

All right, you are using a loop

in this.

The menu is a trable,

which is a, list in itself.

The tea is each individual item.

All right, I got this part as well.

And then we simply go ahead and use

condition, Remember if condition.

So we'll always have

a if condition in this.

No exception if.

And I can go ahead and say iced int.

What did I just did here?

Remember, each of this is a string.

And I can check for the characters

that, hey, I want iced inside tea.

So this can be done because

it's a, whole iterable.

Strings are also iterable.

I can go ahead and look.

I want this to be a part of this tea.

So this whole item should

have iced somewhere in it.

So first.

Nope, the second one.

Surely it has the third one.

Nope, the fourth one will have it,

and the fifth one will not have it.

So each there should be

somewhere iced word into it,

either here or here or here.

So once we find it,

we actually filter that.

So we are looping through it.

We are checking for a condition.

And finally we are actually

collecting this, all of this

inside an expression, which is teas.

And this whole thing will be

collected inside the iced tea.

And I'm pretty sure

you're looking forward.

I want to see this.

I want to see the print

statement of this.

And you're Absolutely correct.

I can just go ahead and say print.

We'll change some of the variables

and do investigative study as well.

I'll just say iced tea and let's

go ahead and print this.

What do we get in return?

So I'll just go ahead and close this.

Open up an integrated terminal

just here, and with the Python

3, I want to run single file.

There we go.

Notice here we have iced

T, lemon T, iced peach T,

and lemon T all up here.

Okay, you might be having.

I do have some questions.

What is this?

T.

Can I call this one as

my underscore tea?

You will immediately

notice an error here.

The notice here, the error

says my T is not defined.

How can you say it is not defined?

Because this variable

actually comes from there.

Each individual item of the tea is

actually called this one here.

This is the syntax part.

So if I go ahead and call this as

myt, I have to call my variable

as myt, then it's all happy.

All right, so this part is all clear.

Now, this part shouldn't make

much of the trouble for you.

This is just any table.

In this case, since we call it

as list comprehension,

it expects that you will provide

a list, or in short array,

then comes up the condition part.

So this condition could be iced

here, but this could also be that.

Hey, if, maybe you want to check

for something different.

Notice here.

This one is also now getting

in trouble because we are

calling everything as myt, so you

should call this as well.

So right now we are checking

for iced in my tea, but I

can also go ahead and check if

my tea is or Mighty dot.

I can use the length operator,

or I can simply go

ahead and say, the length.

Not like that.

If the length of my tea is,

probably greater than, 10,

again, we can just calculate that.

But I want to see the result

of this as well.

So notice here, if I go ahead

for that, all of them are actually

bigger than 10, so that's great.

So, 1, 2, 3, 4, 5,

6, 7, 8, 9, 10, 11.

So we should actually try for 12.

Maybe we can get some different

result just to show you.

So there we go.

Now we have iced T and lemon T.

Because these are three

characters and they are

definitely more than 12.

So we only get the result

if we go ahead and change this sign.

They should be less than 12.

So what we're going to get.

And, I hope you get the power

of it, all right?

It's a pretty fun way

of writing the code, and it's

actually pretty understandable.

Now let's take this one here

or I'll actually go back

to the previous example.

That was pretty much more fun.

So this one.

Yeah, this one was

actually much more fun.

Let's go ahead and copy this

and compare with

the example that we have here.

So notice here, this one says

expression for item in iterable.

Now I hope this is much easier.

So this expression is

actually my tea here.

And then we have this

for matching up.

So item.

This is exactly the item we have

in iterable.

This menu is our iterable.

And the if condition.

The.

The whole condition part is up here.

So I can just go ahead

and wrap this up.

So this is whole condition part.

So.

Told you.

It looks weird at first, but once

you practice this a little bit more,

this will actually become

easier and you will see.

Yeah, this is actually much

fun way of writing Python

and easier as well.
------

All right, so now that you are quite

comfortable with the comprehensions,

at least the list comprehension,

I will challenge you again.

Yes.

The whole part of learning

process is to take enough challenges

and help that so that

your brain exe start working.

So I'll throw up a relatively simpler

challenge first, and then I'll

give you a really complex challenge

and we'll ask you a question.

I'm pretty sure you'll get

it wrong at the first go.

Usually people does.

But that's okay.

You will learn a lot in this one.

So let me take you

on the screen directly.

And we're going to just work with,

the comprehensions first.

So this comprehension next is going

to be the set comprehension.

So 02 set compre py.

All right, good enough.

Fair name.

So how does the set

comprehension work?

And you will be surprised

to know the set comprehension is

almost exactly.

Not almost exactly.

It is exactly same.

It works with the same thing

expression for item

in iterable if condition.

So you might be wondering,

all right, it goes exactly same.

So what can go wrong with this one?

This thing, the first bracket

that makes it as a list.

So if you go ahead and change this

to just like this, it becomes a set.

Is it that much?

Yes, literally is.

But now we are going to focus

more on this one expression.

What does this.

This expression means?

And you will get more clarity on

the lists as well with this example.

That's interesting.

Let me show you this.

So let's go up here.

We'll have a simple, the most

basic example first.

So let's just say we call this as,

favorite, favorite choice.

There we go.

Favorite choice.

And this is going to be a list.

And again, this guy got up again.

So this is how we have it.

All right, let's just say the first,

we have couple of lines of this.

So let's just go with the easy one.

Sub.

So this is my masala chai.

Then we have green T.

And let's just assume

this is my orders.

So I said masala chai again.

And let's just say we have more.

Although lemon is also my favorite.

But let's just say

I've ordered it less.

Lemon chai.

Lemon chai doesn't sound great.

I actually prefer lemon T to call it.

Don't know, for some reason.

We have another one

which is green, T.

And then we have, maybe lichi, chai.

All right, so we can see if we have

this favorite chai as a list.

We have masala chai.

Oh, that's Two times we have green T

which is also two time.

I don't prefer green T but let's

just say if we want to find out

how many unique chais are there.

So definitely masala chai is

one unique green chai is

another one Lemon and Elijah.

So these are unique teas.

How can I find a unique ones?

Whenever there is an idea

of unique ones, you go with the set.

So how does the set work?

I'll just go ahead and say this is

uniquechai and pretty easy if you

know the comprehension that should

be easy and expression for item

in iterable if condition.

So let's not focus much

on the expression first.

Let's start always with

for item in iterable if condition.

So this is how the value should

be read or this is how

you should write it for item

in iterable if condition.

So we'll also do this one and most

of the time you'll see people

actually does exactly same.

So we'll just go ahead and say for

chai in favorite chai's and then

we write the if condition.

So I'll just go ahead and say

for chai in chai's and then the same

for chai in favorites

and automatically I don't have

to put any if condition here.

I can, I will do that in later on.

But if I go ahead and do this

for chai in favorite chais

automatically whatever is coming up.

And since we have started

with the curly braces, I don't

have to write much if condition

automatically the unique

values will come to me and I

just have to store this.

So what we are calling this so chai

so whatever is the final value.

Remember the keyword here, final

expression which is evaluating.

This is what we write

at the very top.

So automatically don't

have to do anything.

I hope you get the idea what

or where I'm going with this.

So if I go ahead and print out the

unique chai, I hope you got the

answer that if I go ahead and say

Python 3 let's just run 02 and

there we go, we got all the unique

values.

Now surely I can go ahead and

write this that hey, just say

there is an if condition and I

go ahead and say calculate the

length of same example, length

of the chai then what do I want

to do?

If it is greater than 8,

then we'll go ahead and do this.

Surely there's a lot of ways

how you can work with this.

You get the idea, you

are now getting it.

Probably 8 is everything

is greater than 8.

Anything less than 8

probably will get nothing.

But I would love to save this

and run this one more time.

So we got the empty set.

You can't see it.

There we go.

So we got the empty set in this one.

So again, there could be many ways

of doing this, but, you got

the idea that how this is being

done and how you can have

the unique values onto this one.

So I'll just remove this if part

because it is not required.

But now you understand

the syntax of it.

But the most important

part now, which will confuse you

for a moment, but you'll get

more clarity into this one.

Let me just go with this.

The thing that will confuse

you next is going to be something

a little bit complex.

So you got the idea

how the syntax works.

So expression for item in iteratable.

If condition.

If you have the condition,

that's great.

Sometimes you can avoid it.

We just saw an example.

But what goes in this expression?

Okay, we have seen this,

that whatever you write

it here goes up here.

But what if we have

some complex example?

I'll write a complex example for you.

So let's just say we have recipes.

And this recipes is a dictionary.

What does dictionary does?

It has a key value pair.

So we have a, masala chai.

And the value is going

to be an array.

Very interesting.

So we have ginger.

There we go.

Another masala that

we have is cardamom.

And the last one that

we have is clove.

All right, we'll have a comma,

and we'll duplicate it two times.

So this time.

Oh, this should be

masala, not masal chai.

This one is going to be elaichichai.

And for the lychee, we

are using cardamom.

And the next one.

Oh, this should be cardamom.

Again, ignore the typos.

This one is having milk, but we

don't have anything else.

Again, this could be.

This is just recipe.

It could be anything.

All right, the last one that

we have is going to be spicy.

For the spicy chai, we

definitely want to put ginger.

We don't want to put cardamom.

We will put black pepper.

That's going to be very, very spicy.

And clove is also good.

So very spicy chai.

All right, so we have a recipe.

Now.

We want to find

all the unique spices.

Yeah, this one is complex.

You get the idea.

All right, so ginger is the one,

but ginger is also here.

So we need to figure out a way

how we can find out all the unique,

spices into this one.

So first, let's go ahead and work

with the unique, spices.

So can we go ahead for

the uniqueness, since the keyword is

unique, can we use this one?

All right, now all we have

to do is write comprehension.

Now here's the interesting part.

We actually will use

the underscores here.

Many of the underscores, because

we are about to fill this.

All right, the step one

is loop through it.

So I'll just go ahead and say

for ingredients in recipe.

So if you go ahead and work

with this recipe, this is a key

value pair, and you are not

iterating through it right now.

You are just referencing it.

It's not directly iteratable.

But I know one thing that if I

have a dictionary, if I put up

a dot here, I can access all

the keys or the values if I go

ahead and run the values like

this.

Now I have all the values.

So first iteration will go

like this, the second will

go like this, and the third

one will go like this one.

But if I go ahead and just

say keys, then I'll iterate

over this guy first, then this

guy, and then this one.

All right, so then the step

one, I'm actually going through

with all this value.

Let me go ahead and get

more room for myself.

So this is the part one.

All right.

Notice here we says for item

in iterable, and then we have

always seen the if condition.

Now, it doesn't always need

to be if condition.

You can actually write

more code after this.

This is the interesting part,

but everywhere the syntax is same.

So once I'm inside this,

now I'm iterating, I'm going

through with this one.

So can I run a loop

on this one as well?

And yes, you can.

You can just go ahead and say

just a space and say four.

And let's call this

one as a spice in.

And I, will call this one as

ingredients, because remember, you

are targeting this as ingredients.

So for spice, that means for

each item in this is what we are

referencing as ingredients.

Got it.

Very interesting way

of writing the code.

But the bigger question here

is what should I write

in place of this underscore?

Should I write ingredients

or should I write spice?

Go ahead and vote for it.

I would wait for it.

Try this out.

This is very fun.

Now most of the people will

say ingredients, because

this is what we have seen.

Whatever we write here,

we go ahead and use it in expression

if we are using item.

So we go ahead and write

in the expressions here, we have

seen mighty, always mighty.

Goes up here.

But no, this is not correct.

This is not how it works.

Whatever the ultimate value you

return from this whole thing

is actually going in the expression.

So whatever the whole thing you are

trying to use or trying to go with

this, that actually ultimate goes.

So ingredients in this

case is a middleman.

We are just using it

for storing a temporary value inside

this, and ultimately we

are checking it for spice.

So the value that will go here

is going to be spice here.

There we go.

And I, know this is a lot.

That's why I say initially,

it is very tricky

to understand the comprehension.

But after watching this video,

you'll realize,

okay, this is a very extreme case.

And that's why I'm here to teach

about the extreme cases.

Now, if I go ahead and simply

say that I want to print,

the unique spices,

I hope we'll get the results.

So I'll just go back

onto this syntax.

All right, let's open this

up and try to run this.

And notice here we got

the clove, cardamom, ginger,

black pepper, and milk.

We were able to get

unique values out of it.

Very interesting aspect of dealing

the things, especially when we

have these set comprehension.

I'm pretty sure you have not seen

anybody going this much depth in

this, but this is a very use case.

It took us some time to actually

figure out this use case,

but now you have more confidence.

All right, I truly understand

what goes inside this.

And every single time.

Now I'll write this syntax

of comprehension.

I'll go and start with a loop

first, because this is.

Or this can be filled later on.

So I hope this was,

a pretty fun exercise for you.

____
All right, so we have seen quite

a lot and I hope you are having fun

with the comprehensions.

And now what I want you to do is

let's go ahead and work with

the dictionary as a comprehension,

which is very interesting actually.

I don't have too much

of the tricks remaining with me

in the comprehension.

Just one more.

But it will help you to understand

dictionaries like quite

in detail and quite in depth.

So I have created a new file which

I've called it as dictcompre for py.

Very innovative name.

And let's call this one as.

Okay, so how does

the dictionary actually works?

So let's just go ahead

and copy this one.

So this is my dictionary

and I want to work with this.

And the thing with the dictionary is

that you can actually

go ahead and copy this.

The set also works with the curly

braces, and dictionary also

works with the curly braces.

The only difference is how you

store the value as a final

expression, if this expression is

actually a key value pair.

So if we have a key and then a value.

So if we are storing this as

an expression, this will

be treated as dictionary.

Otherwise this is regular one.

And I'll show you one.

Really nice and a neat

example for this one.

You'll love the example.

So let's just say we go back and we

have some of the tea prices.

So let's just say tea prices.

And we have all these prices

in inr, which is Indian rupees.

And I have a dictionary.

And for this dictionary, let's

just say we have masala chai,

which is right now 40 rupees.

It will be really pennies

in the dollars.

But we'll just do that.

We also have green, chai or

green T actually sounds better.

And then we have the green T,

which will be, let's just say 50.

And then we have one more.

We'll just have three.

You can add more if you wish to have.

I'll have lemon T.

Again, favorite one.

And this is bit expensive.

Let's just say 200.

All right, now here's the thing.

I want to convert all

of these prices into dollars.

So all the prices needs

to be divided by 80.

80 rupees.

It is general average right now.

How can I do this?

I have to create a fresh dictionary.

So comprehensions comes

really handy in this case.

And we'll directly write them just

like we have learned right now.

I'll just go ahead and say, but this

time this is in USD and the way how

it works again Same just like list.

We go like that.

And first of all we keep them as

underscore because I don't know

what to fill this up here.

I'll just go ahead and say

for and then I have to loop through.

So far we have been going through

with only, one item itself.

But now we want to worry

about key as well as value.

So I have what's come back as

a return value are two things.

I'll call them as tea and price.

This is just my regular loops,

nothing fancy in this.

And I have to say

in and then tea price is inr.

This is the looping part of it.

All right, let's get

more space for us.

And then what you want to do

in this, I want to go

ahead and take, the prices.

So for this I have to actually grab

all of this value.

So if I go ahead and say just the tea

prices inr it's not going to work.

I have to say either

dot keys or dot values.

Or if I want to grab both of them,

I have a method for that.

We studied that

that is known as items.

I have to run this.

So I have got now the whole thing.

So in each of the tea prize, I get

this one in the first iteration,

this one in the second one,

and this one in the third one.

All right, got it.

But what we're going to put

this here and it hasn't.

We haven't yet divided

it back with the price.

So how we're going to get it.

So this is where

the expression comes up.

Expression is something

that you want to return.

In this case, I want

to return tea as a price.

tea and a price here.

So the way how I'm going to store

this, I'll call this one as a tea

then colon and then the price here.

So this will be exactly.

We have done nothing.

We have just looped through it, got

the value and we're storing it.

But I can do something interesting.

I can just go ahead

and divide the price 80.

So before saving the price,

now this will be evaluated.

This is an expression which will

be evaluated and you will

get all the prices in dollars.

So told you comprehension are a way

of shrinking your code.

It makes logic everything.

You just have to start reading

from the for loop always and always.

And then whatever comes back,

this is always towards the end

the expression says something

like this, for all of my

items here in the tea prices

get me back tea and prices.

This is I'm sending back

and then I'll just divide it

by 80 super easy.

But really fun.

Told you it's really fun.

And.

And in the very last I'm going

to go ahead and print

the tea prices in the USD.

Let's go ahead and grab it like this

And I will love to run Python.

Python.

And this time we are running.03.

There we go.

So I told you it's

almost like pennies.

So 0.5 which makes sense.

80.

So this is 0.5 and then we have all

of this in this and surely

you can use your backticks.

You can use your formatted strings.

Not backticks, the formatted strings.

Whatever you wish to have.

You can just go ahead and work

with this super easy.

But I hope you are now

somewhat in there between that.

Okay, I'm getting it.

I'm started to loving it

but I still need more practice

and that is totally fine.

That is totally okay.

So this was it.

____
All right, so let's talk about

the final type of comprehension,

which is generator comprehension.

Now, in order to understand

the generators, this is your first

preview of understanding them.

And it's easy, but you need

to understand what happens

behind the scene in front.

If I just give you any example,

there is no such example that

I have, which has millions

of record that I can show you.

Okay, this one is

faster, this one is not.

Generators are used just and just

for saving the memory, which is not

just, it is a really huge aspect.

Most of the Python programs

that you see are not really

caring much about the memory.

But if you're a good

software engineer, you do

really care about memory.

Most of the Python engineers, they

work with the heavy machines, which

has around, 64 GBs of RAM or 128 GBs

of RAM or probably works in the GPU.

But if your program is efficient,

it can do a lot of job

and make Python functions faster.

It's already a slow language, but if

we can do something about the memory

and make it more faster,

that is what exactly generator does.

The syntax is pretty

easy, you will love that.

But just get this, this is used

entirely for saving the memory.

You don't see them here

in these small examples.

But remember, if you want

to save memory in some of the cases,

then it's the best thing.

So again, it's a super easy one.

So we have the final one here.

Remember generators?

Yep, that's what we are

talking about, generator.

So if I go ahead and wrap this up,

so how does the syntax look like?

And you'll be surprised.

Exactly.

Same.

The only thing that changes

in this is they start with

parenthesis and that is it.

That is your generator expression for

item in iterable, if condition or

for loop or whatever you want to do.

Further, you can go

ahead and do that.

Can we go ahead and take

an example of this one?

Surely.

First I'll tell you how it

works actually and what's

the difference between them?

So you might have seen, for

example, I can just use the square

brackets and can get exactly

same result for X, in, items.

And there is another case that

we have, or we have to put

an expression X for x in items.

So this is our first

case that we have seen.

And there is another one

which actually goes through

with just like this.

So apart from these parentheses,

technically there is no

difference between, this piece

of code and this piece of code.

But the only difference is this piece

of code actually makes the entire

list in the memory it generates

it immediately and everything

is stored in the memory.

On the other hand, this one actually,

gives you one item at a time.

This is like a stream.

So always remember, this thing,

is going to make a list

or make entire list, in memory.

So this is the part where we go

with the square brackets.

So this is part for this.

And this one is more like a stream.

So all of your memory is

not clogged at once.

It actually gives you a constant

flow of the things as you require

them or as you process them.

Let me go ahead and show

you how it actually works.

It's actually super easy example,

don't you worry on that part.

So I'll take you onto the screen.

We'll close all of this.

And this, is probably last video

in this section, hopefully.

And this one is generator compre py.

All right, so let's just

say we have a, daily sales.

And this could be like

hundreds of value.

We cannot write hundreds

of values as of now.

I know we can use range, but I

don't want to go with that.

So let's just say we have

the daily sales and we'll

have some of the values.

So let's just say we have 5, 10, 12,

7, 3.

What else you can have?

Let's just say 8, 9, 15.

You can have more values, but let's

just say we have hundreds of values.

In this case, you want to find out

that what was the total cup sold?

One by one.

So we want to find out, analyze that,

and only want to figure out if

the sale is above the 5.5rupees.

So any sale which is above 5 rupees,

I want to calculate the sum of that.

So can we find them out?

I guess yes, that is super easy.

So you want to find out total cups,

but that are, above three rupees.

So how can we do that?

You, can just go ahead

and make it like this.

Hey, I want a list comprehension,

something like that.

But I'll show you

a neat trick for that.

Let's go with

the generator comprehension.

In this one we'll go with underscore

again, just like a syntax.

So for sale in daily,

sales, we know this part.

We can use conditions pretty easy.

We'll call this one as sale,

which is going to be above 5.

So exactly the same syntax.

And what goes into this one?

This empty one here?

Of course, you get the idea

that we get the sale.

Now this will feel like that.

Okay, we got all the values

up here just like this.

First of all, let's print this.

Let's see what actually

goes inside this.

This will actually probably surprise.

I'll just go ahead

and say Total Cups.

Yep, that's the one I want

and I want to see the result.

All right, so no big deal.

Python 3,04 and get like this.

So we get this notice here

generator object.

So it's not usable right now.

Generator objects need

to be consumed since they are

streaming this one by one.

If I go ahead and change this,

that, hey, I will just go ahead

and use this, this will be a whole

different story altogether.

Now notice here, if I go ahead

and run this, this gives you

a list directly and that is.

Okay, that's exactly what I want.

And now further through this

list I have to go through with

the values I have to say that,

okay, let's create a global variable

which says total sum.

If I want to know the sale addition

of all of this, then loop

through it all that or probably

can use a comprehension again.

But what the generator allows you

to do is if I go back and turn

this up into parenthesis I can

use inbuilt methods like filter.

There's one method which is sum.

You provide a iterable to it and it

automatically makes the sum of it.

And this will be a memory

efficient operation because you're

not just throwing all the memory

of hundreds of this.

The sum is given one by one.

So automatically the stream

of values are given to it.

And once you actually do this,

what you're going to notice we get

the result exactly what we want.

But this is a memory

efficient operation.

All right, so the whole point of

teaching you or giving you a glimpse

of generator is so that you

understand what happens behind the

scene and you also get to know about

a little bit on the sum operation

which we can do.

The sum operation can be done

on variety of other things as well.

But what we have done here is

a very memory efficient code.

This is very rare to see

that somebody writes that.

But eventually you'll see that if

you work really good in the python,

you, you will write similar

code out a similar piece of code.

That is it for this video.

Hope you've enjoyed this section.

Pretty fun, a little bit new,

little scary, but we have learned

a lot and that's kind

of a mixed feeling that we get.