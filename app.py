# # class TagCloud:
# #     def __init__(self):
# #         self.tags = {}
# #
# #
# #     def add(self,tag):
# #         self.tags[tag.lower()] = self.tags.get(tag.lower(), 0) +1
# #
# #     def __getitem__(self, tag):
# #         return self.tags.get(tag.lower())
# #
# #     def __setitem__ (self, tag, count):
# #         self.tags[tag.lower()] = count
# #
# #     def __len__(self):
# #         return len(self.tags)
# #
# #     def __iter__(self):
# #         return iter (self.tags)
# #
# #
# #
# # cloud = TagCloud()
# # print(cloud.tags)
# # cloud.add("python")
# # cloud.add("Python")
# # cloud.add('python')
# # print(cloud.tags)
# #
# # #Private Members
# # class TagCloud:
# #     def __init__(self):
# #         self.__tags = {}
# #
# #     def add (self, tag):
# #         self.__tags[tag.lower()] = self.__tags.get(tag.lower(),0) + 1
# #
# #     def get_tags(self):
# #         return self.__tags
# #
# # cloud = TagCloud()
# # cloud.add("python")
# # print(cloud.get_tags())
# # print(cloud.__dict__)
# #
# #
# # #Inheritance
# # class Animal:
# #     def eat(self):
# #         print("i'm eating ass")
# #
# #     def sleep(self):
# #         print("i'm sleeping")
# #
# # class Dog(Animal):
# #     def bark(self):
# #         print('woof woof')
# #
# # d = Dog()
# # d.eat()
# #
# # class Dog(Animal):
# #     def sleep(self):
# #         print("I fart in my sleep")
# #
# # d = Dog()
# # d.sleep()
# #
# #
# # class Dog(Animal):
# #     def sleep(self):
# #         super().sleep()
# #         print("i eat ass in my sleep")
# #
# #
# # d = Dog()
# # d.sleep()
# #
# # class Animal:
# #     def __str__(self):
# #         return "I am an animal"
# #
# # a = Animal()
# # print(a)
#
# #A Good Eg of Inheritance
#
# class InvalidOperationError(Exception):
#     pass
#
# class Stream:
#     def __init__(self):
#         self.opened = False
#
#     def open(self):
#         if self.opened:
#             raise InvalidOperationError('Stream is already open')
#         self.opened = True
#
#     def close(self):
#         if not self.opened:
#             raise InvalidOperationError('Stream is already close')
#         self.opened = False
#
# class FileStream(Stream):
#     def read(self):
#         #print ('reading data from a file')
#         return "I'm so horny for u"
#
# class NetworkStream(Stream):
#     def read(self):
#         #print ('reading data from a network')
#         return "Come, let's fuck tonight"
#
# def process_stream(stream):
#     stream.open()
#     data = stream.read()
#     print(f'here is your {data}, bitch!')
#     stream.close()
#
# f = FileStream()
# n = NetworkStream()
#
# process_stream(f)
# process_stream(n)
#
# # f = FileStream()
# # def process_stream(f):
# #     f.open()
# #     data = f. read()
# #     print(f'here is your {data}, bitch')
# #     f.close()
# # process_stream(f)
# #
# # n = NetworkStream()
# # def process_stream(n):
# #     n.open()
# #     data = n. read()
# #     print(f'here is your {data}, hoe')
# #     n.close()
# # process_stream(n)
# #
#
#
#
#
# #POLYMORPHISM
#
# from abc import ABC, abstractmethod
#
# class UIControl(ABC):
#     @abstractmethod
#     def draw(self):
#         pass
#
#
# class TextBox(UIControl):
#     def draw(self):
#         print("Textbox")
#
# class DropDownList(UIControl):
#     def draw(self):
#         print ("DropDownList")
#
# def draw(control):
#     control.draw()
#
# ddl = DropDownList()
# textbox = TextBox()
#
# draw(ddl)
# draw(textbox)
#
# def draw(controls):
#     for control in controls:
#         control.draw()
#
# draw([textbox, ddl])
#
#
#
#
# #Extending Built-in Types
# class Text(str):
#     def duplicate(self):
#         return self + self
#
# text = Text("roger")
# print(text.duplicate())
#
#
# class TrackableList(list):
#     def append(self, object):
#         print("Append called")
#         super().append(object)
#
# list = TrackableList()
# list.append(1)
#
# print(list)
#
#
# import Modules
# print(Modules.greet("roger"))