# A = type('Point', (), {})
# print(A)
# print(A.mro())
# print(type(A))

# B = type('Assassin', (), {'HP': 10, 'Charisma': 11, 'Intelligence': 12, 'Dexterity': 14})
# print(type(B))
# print(B)
# # print(B.__mro__)
# # print(B.mro())
#
# from for_practice import Paladin
# print(Paladin)


# def assassin(name, base, attrs):
#     attrs.update({'HP': 10, 'Strength': 12, 'Dexterity': 14, 'Intelligence': 13})
#     return type(name, base, attrs)
#
# class Assassin(metaclass=assassin):
#     def get_hp(self):
#         return assassin.__name__
#
# a = Assassin()
# print(a.get_hp())


# def assassin(name, base, attrs):
#     def character_stats(self):
#         self.HP = 10
#         self.SPEED = 12
#         self.DEXTERITY = 13
#         self.INTELLIGENCE = 12
#         self.CHARISMA = 11
#     attrs['__init__'] = character_stats
#     return type(name, base, attrs)
#
# class Assassin(metaclass=assassin):
#     def get_hp(self) -> str:
#         return f"Assassin's HP: {self.HP}"
#
#     def get_speed(self) -> str:
#         return f"Assassin's speed: {self.SPEED}"
#
#     def get_dexterity(self) -> str:
#         return f"Assassin's dexterity: {self.DEXTERITY}"
#
#     def get_intelligence(self) -> str:
#         return f"Assassin's intelligence: {self.INTELLIGENCE}"
#
#     def get_charisma(self) -> str:
#         return f"Assassin's charisma: {self.CHARISMA}"
#
# a = Assassin()
# print(a.get_hp())
# print(a.get_speed())
# print(a.get_dexterity())
# print(a.get_intelligence())
# print(a.get_charisma())


#meta-function

# def uppercase_attributes(name, base, attrs):
#     new_attrs = {}
#     for key, value in attrs.items():
#         if key.startswith('__') and key.endswith('__'):
#             new_attrs[key] = value
#         else:
#             new_attrs[key.upper()] = value
#
#     return type(name, base, new_attrs)
#
# class MyAPI(metaclass=uppercase_attributes):
#     def get_data(self):
#         return 'data'
#
#     status = 'active'
#
# api = MyAPI()
# print(api.GET_DATA())
# print(api.STATUS)


# def log_method(name, base, attrs):
#     new_attrs = {}
#     for key, value in attrs.items():
#         if key.startswith('__') and key.endswith('__'):
#             new_attrs[key] = value
#         elif callable(value):
#             def wrapper(*args, v=value, **kwargs):
#                 print(f"Call the method: {v.__name__}")
#                 return v(*args, **kwargs)
#             new_attrs[key] = wrapper
#         else:
#             new_attrs[key] = value
#     return type(name, base, new_attrs)
#
# class UserAction(metaclass=log_method):
#     def registration(self):
#         return "Successfully registered!\n"
#
#     def login(self):
#         return "Successfully logged in!\n"
#
#     def logout(self):
#         return "Successfully logged out.\n"
#
#     def delete_account(self):
#         return "Account successfully deleted.\n"
#
# user = UserAction()
#
# user1 = user.login()
# print(user1)
#
# user2 = user.logout()
# print(user2)
#
# user3 = user.delete_account()
# print(user3)
#
# user4 = user.registration()
# print(user4)

#Descriptor

# class NonNegative:
#     def __init__(self, name):
#         self.name = name
#
#     def __get__(self, instance, owner):
#         return instance.__dict__.get(self.name, 0)
#
#     def __set__(self, instance, value):
#         if value < 0:
#             raise ValueError(f"The {value.name} can't be negative")
#         else:
#             instance.__dict__[self.name] = value
#
# class Warrior:
#     hp = NonNegative('hp')
#     damage = NonNegative('damage')
#
# class Weapon:
#     damage = NonNegative('damage')
#
# test = Warrior()
# test.hp = 20
# test.damage = -10
# print(test.hp)
# print(test.damage)


#Sorting Algorithms
# def bubble_sort_early_exit(arr: list) -> list:
#     for i in range(len(arr)):
#         flag = False
#         for j in range(len(arr)-i-1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 flag = True
#         if flag is False:
#             break
#
#     return arr
#
#
# array = [64, 34, 25, 12, 22, 11, 90]
# print(bubble_sort_early_exit(array))

# def triplet_sum(arr: list, target: int) -> bool:
#     for i in range(len(arr)):
#         flag = False
#         for j in range(len(arr) - 1):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 flag = True
#         if flag is False:
#             for i in range(len(arr)):
#                 for j in range(len(arr)):
#                     if arr[i] + arr[j] == target:
#                         return True
#     return False
#
# array = [1, 4, 45, 6, 10, 8]
# print(triplet_sum(array, 13))


# def triplet_sum(arr: list, target: int) -> bool:
#     for i in range(len(arr)):
#         first_num = arr[i]
#         seen = set()
#
#         for j in range(i + 1, len(arr)):
#             second_num = arr[j]
#
#             third_num = target - first_num - second_num
#             if third_num in seen:
#                 return True
#             else:
#                 seen.add(second_num)
#     return False
#
# array = [1, 4, 45, 6, 10, 8]
# print(triplet_sum(array, 13))


# def insertion_sort(arr: list) -> list:
#     for i in range(1, len(arr)):
#         j = i
#         while arr[j - 1] > arr[j] and j >= 0:
#             arr[j - 1], arr[j] = arr[j], arr[j - 1]
#             j -= 1
#     return arr
#
# array = [2, 6, 5, 1, 3, 4]
# print(insertion_sort(array))


# class LinkedList:
#     class Node:
#         def __init__(self, value):
#             self.value = value
#             self.next = None
#
#     def __init__(self):
#         self.head = None
#         self.tail = None
#
#     def linked_list_insertion_sort(self):
#         if not self.head:
#             return None
#
#         sorted_head = None
#         current = self.head
#
#         while current:
#             next_node = current.next
#
#             if not sorted_head or current.value < sorted_head.value:
#                 current.next = sorted_head
#                 sorted_head = current
#             else:
#                 search = sorted_head
#                 while search.next and search.next.value < current.value:
#                     search = search.next
#
#                 current.next = search.next
#                 search.next = current
#
#             current = next_node
#         self.head = sorted_head
#
#         current = self.head
#         while current and current.next:
#             current = current.next
#         self.tail = current
#         return True
#
#     def add(self, value: int) -> None:
#         new_node = self.Node(value)
#
#         if not self.head:
#             self.head = new_node
#             self.tail = new_node
#             return
#
#         self.tail.next = new_node
#         self.tail = new_node
#
#     def search(self, value: int) -> str:
#         if not self.head:
#             return f"Linked list not exist"
#
#         current = self.head
#         while current is not None:
#             if current.value == value:
#                 return f"Search result: {current.value}"
#
#             current = current.next
#         return f"Not exist in Linked list"
#
#     def delete(self, value: int) -> str:
#         if not self.head:
#             return f"Linked list not exist"
#
#         if self.head.value == value:
#             self.head = self.head.next
#             if not self.head:
#                 self.tail = None
#             return f"Successfully deleted"
#
#         current = self.head
#         previous = None
#
#         while current:
#             if current.value == value:
#                 previous.next = current.next
#                 if current == self.tail:
#                     self.tail = previous
#                 return f"Successfully deleted"
#
#             previous = current
#             current = current.next
#         return "Not exist in Linked list"
#
#
# ll = LinkedList()
# ll.add(30)
# ll.add(20)
# ll.add(10)
# print(ll.head.value)
# print(ll.head.next.value)
# print(ll.head.next.next.value)
#
# print(ll.search(20))
# # print(ll.delete(30))
#
# ll.linked_list_insertion_sort()
# print(ll.head.value)
# print(ll.head.next.value)
# print(ll.head.next.next.value)


#Without incapsulate
# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance
#
# account = BankAccount(100)
# account.balance = -200
# print(account.balance, "Negative balance!")
# account.balance = "Wrong data type!"
# print(account.balance)


#With incapsulate
# class BankAccount:
#     def __init__(self, initial_balance: int) -> None:
#         self.__balance = initial_balance if initial_balance >= 0 else 0
#
#     def get_balance(self, amount: int) -> int:
#         return self.__balance
#
#     def deposit(self, amount: int) -> str:
#         if amount < 0:
#             return "Can't deposit negative value"
#         self.__balance += amount
#         return f"New current balance: {self.__balance}"
#
#     def withdraw(self, amount: int) -> str:
#         pass
#
#
# class Major:
#     def __init__(self, name: str, major: str) -> None:
#         self.name = name
#         self.major = major
#
#     def greetings(self) -> str:
#         return f"Hello, from {self.name}! My major is {self.major}"
#
# class Engineer(Major):
#     def how_are_you(self) -> str:
#         return f"{self.name} asks how things are?"
#
#     def about_work(self) -> str:
#         return f"I'v been an {self.major} for 5 years now!"
#
# class DevOps(Major):
#     def __init__(self, name: str, major: str, years: int) -> None:
#         super().__init__(name, major)
#         self.years = years
#
#     def about_me(self) -> str:
#         return f"Hi, my name is {self.name}, im"

# p = Engineer('Roy', 'Engineer')
# print(p.greetings())
# print(p.how_are_you())
# print(p.about_work())





# def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
#     output = []
#     def bt(start_index: int, current_sum: int, path: list[int]):
#         if current_sum == target:
#             return output.append(path[:])
#
#         if current_sum > target:
#             return
#
#         for i in range(start_index, len(candidates)):
#             path.append(candidates[i])
#             bt(i, current_sum + candidates[i], path)
#             path.pop()
#
#     bt(0, 0, [])
#     return output
#
# print(combination_sum([2,3,6,7], 7))


# def permutations(nums: list[int]) -> list[list[int]]:
#     if len(nums) == 0:
#         return [[]]
#
#     combinations = permutations(nums[1:])
#     res = []
#
#     for inner_list in combinations:
#         for i in range(len(inner_list) + 1):
#             inner_copy = inner_list.copy()
#             inner_copy.insert(i, nums[0])
#             res.append(inner_copy)
#     return res
#
# print(permutations([1,2,3]))

# def evklid(a: int, b: int) -> float:
#     while b:
#         a, b = b, a % b
#     return abs(a)
# print(evklid(30, 3))


# def find_degrees(matrix: list[list[int]]) -> list[int]:
#     ans = []
#     for i in range(len(matrix)):
#         ans.append(0)
#         for j in range(len(matrix)):
#             if matrix[i][j] == 1:
#                 ans[i] += 1
#
#     return ans
#
# print(find_degrees([[0,1,1,], [1,0,1], [1,1,0]]))

# def min_operations(nums: list[int], k: int) -> int:
#     sum_of_array = 0
#     minimum_operations = 0
#
#     j = len(nums) - 1
#     for i in range(len(nums)):
#         if i < j:
#             sum_of_array += nums[i] + nums[j]
#             j -= 1
#
#     if sum_of_array % k == 0:
#         return minimum_operations
#
#     for j in range(len(nums)):
#         nums_copy = nums.copy()
#         sum_copy = sum_of_array
#         operations_copy = minimum_operations
#         while nums_copy[j] != 0:
#             nums_copy[j] -= 1
#             operations_copy += 1
#             sum_copy -= 1
#             if sum_copy % k == 0:
#                 minimum_operations = operations_copy
#                 return operations_copy
#
#     return minimum_operations
#
# print(min_operations([3,2], 6))


# def min_operations(nums: list[int], k: int) -> int:
#     sum_of_array = 0
#     minimum_operations = 0
#
#     j = len(nums) - 1
#     for i in range(len(nums)):
#         if len(nums) == 2:
#             sum_of_array += nums[i] + nums[j]
#             break
#         if i < j:
#             sum_of_array += nums[i] + nums[j]
#             j -= 1
#
#     if sum_of_array % k == 0:
#         return minimum_operations
#
#     for j in range(len(nums)):
#         sum_copy = sum_of_array
#         nums_copy = nums.copy()
#         operations_copy = minimum_operations
#         while nums[j] != 0:
#             nums_copy[j] -= 1
#             operations_copy += 1
#             if nums_copy[j] == 0:
#                 nums = nums_copy
#                 minimum_operations = operations_copy
#             sum_copy -= 1
#             if sum_copy % k == 0:
#                 return operations_copy - minimum_operations
#
#     return minimum_operations
#
# print(min_operations([3, 2], 6))

# def min_operations(nums: list[int], k: int) -> int:
#     if sum(nums) % k == 0:
#         return 0
#
#     operations = 0
#     for i in range(len(nums)):
#         while nums[i] != 0:
#             nums[i] -= 1
#             operations += 1
#             if sum(nums) % k == 0:
#                 return operations
#
#     return operations
#
# print(min_operations([3,9,7], 5))


# def decrypt(code: list[int], k: int) -> list[int]:
#     if k == 0:
#         return [0] * len(code)
#
#     n = len(code)
#     output = code.copy()
#     current_sum = 0
#     left, right = 0, 0
#     for i in range(len(code)):
#         if k > 0:
#             left, right = 1, k
#             output[i] = current_sum
#         if k < 0:
#             output[i] = sum(code[((i - k) % n):i])
#
#     return output
#
# print(decrypt([5,7,1,4], 3))


# def subarray_max_sum(nums: list[int], k: int) -> int:
#     max_sum = 0
#     for i in range(len(nums)):
#         if sum(nums[i:i+k]) > max_sum:
#             max_sum = sum(nums[i:i+k])
#     return max_sum
#
# print(subarray_max_sum(nums = [2, 1, 5, 1, 3, 2], k = 3))

# def defuse_bomb(nums: list[int], k: int) -> list[int]:
#     n = len(nums)
#     output = [0] * n
#
#     if k == 0:
#         return output
#
#     for i in range(n):
#         if k > 0:
#             for j in range(i + 1, i + 1 + k):
#                 output[i] += nums[j % n]
#         elif k < 0:
#             for j in range(i - 1, i - 1 - abs(k), -1):
#                 output[i] += nums[j % n]
#
#     return output
#
# print(defuse_bomb([5,7,1,4], 3))
#
# arr = [5,7,1,8]
# n = len(arr)
# for i in range(n):
#     print(arr[(i + 1) % n])

# def substrings_contraints(binary: str, x: int) -> int:
#     if len(binary) == 0:
#         return 0
#
#     count = 0
#     for i in range(len(binary)):
#         for j in range(i+1):
#             if binary[i:j]
#
#     return count
#
# substrings_contraints("10101", 1)

# def dynamic_sliding_window(s: str, k: int) -> int:
#     left = 0
#     count_0 = 0
#     count_1 = 0
#     total_substrings = 0
#
#     for right in range(len(s)):
#         if s[right] == '0':
#             count_0 += 1
#         else:
#             count_1 += 1
#
#         while count_0 > k and count_1 > k:
#             if s[left] == '0':
#                 count_0 -= 1
#             else:
#                 count_1 -= 1
#             left += 1
#
#         total_substrings += (right - left + 1)
#
#     return total_substrings
#
# print(dynamic_sliding_window("10101", 1))


# def sliding_window(s: str) -> int:
#     l = 0
#     longest = 0
#     no_dupl = set()
#     n = len(s)
#
#     for r in range(n):
#         while s[r] in no_dupl:
#             no_dupl.remove(s[l])
#             l += 1
#         w = (r - l) + 1
#         longest = max(longest, w)
#         no_dupl.add(s[r])
#     return longest
#
# print(sliding_window('pwwkew'))

# def find_max_avg(nums: list[int], k: int) -> float:
#     max_avg = 0
#     n = len(nums)
#     for i in range(n - k):
#         print(nums[i:k+i])
#         if max_avg < (sum(nums[i:k+i]) / k):
#             print("Sum from i to k:", sum(nums[i:k+i]))
#             print("Sum from i to k / k", sum(nums[i:k+i]) / k)
#             max_avg = sum(nums[i:k+i]) / k
#     return max_avg
# print(find_max_avg([1,12,-5,-6,50,3], 4))


# def children_and_cookies(g: list[int], s: list[int]) -> int:
#     i = 0
#     j = 0
#     while i < len(g) and j < len(s):
#         if s[j] >= g[i]:
#             i += 1
#         j += 1
#     return i
# print(children_and_cookies([1,2,3], [1,1]))

# def greedy(prices: list[int], k: int) -> int:
#     prices.sort(reverse=True)
#     for i in range(min(k, len(prices))):
#         prices[i] = prices[i] // 2
#     return sum(prices)
# print(greedy([4,4,4], 5))


# def minimum_cost(nums: list[int]):
#
#     def partition(arr, low, high):
#         pivot = arr[high]
#         i = low - 1
#
#         for j in range(low, high):
#             if arr[j] < pivot:
#                 i += 1
#                 arr[i], arr[j] = arr[j], arr[i]
#
#         arr[i + 1], arr[high] = arr[high], arr[i + 1]
#         return i + 1
#
#     def quick_sort(arr, low, high):
#         if low < high:
#             pi = partition(arr, low, high)
#             quick_sort(arr, low, pi - 1)
#             quick_sort(arr, pi + 1, high)
#         return arr
#
#     first_element = nums[0]
#     rest_elements = nums[1:]
#     new_nums = quick_sort(rest_elements, 0, len(rest_elements) - 1)
#     first_element += sum(new_nums[0:2])
#     return first_element
#
#
# print(minimum_cost([10,3,1,1]))

# def minimum_cost(nums: list[int]) -> int:
#     print(nums)
#     f = nums[0]
#     nums = nums[1:]
#     nums.sort()
#     return f + nums[0] + nums[1]
#
# print(minimum_cost([10,3,1,1]))

# def balanced_strings(s: str) -> int:
#     balanced = 0
#     result = 0
#     for char in s:
#         if char == 'L':
#             balanced += 1
#         else:
#             balanced -= 1
#
#         if balanced == 0:
#             result += 1
#     return result
#
# print(balanced_strings("RLRRLLRLRL"))


# class Node:
#     def __init__(self, value: int = 0) -> None:
#         self.value = value
#         self.next = None
#
# class LinkedList:
#     def __init__(self):
#         self.head = None
#
#     def add(self, value: int) -> None:
#         new_node = Node(value)
#         if not self.head:
#             self.head = new_node
#             return
#
#         current = self.head
#         while current.next is not None:
#             current = current.next
#
#         current.next = new_node
#         return
#
#     def search(self, value: int) -> int | None:
#         if not self.head:
#             return None
#
#         current = self.head
#         while current is not None:
#             if current.value == value:
#                 return current.value
#             current = current.next
#         return None
#
#     def greatest_common_divisors(self) -> None:
#         if not self.head:
#             return None
#
#         current = self.head.next
#         prev = self.head
#
#         while current is not None:
#             new_node = Node()
#             a = prev.value
#             b = current.value
#             while a % b != 0:
#                 a, b = b, a % b
#             if a % b == 0:
#                 new_node.value = b
#                 new_node.next = current
#                 prev.next = new_node
#             prev = prev.next.next
#             current = current.next
#         return None
#
# if __name__ == '__main__':
#     ll = LinkedList()
#     for i in [10, 8, 3]:
#         ll.add(i)
#
#     ll.greatest_common_divisors()
#
#     current = ll.head
#     while current is not None:
#         print(current.value, end=" ")
#         current = current.next


# def multiply_strings(num1: str, num2: str) -> str:
#     new_num1, new_num2 = 0, 0
#     for digit in num1:
#         new_num1 = (new_num1 * 10) + (ord(digit) - ord("0"))
#
#     for digit in num2:
#         new_num2 = (new_num2 * 10) + (ord(digit) - ord("0"))
#
#     return str(new_num1 * new_num2)
#
# print(multiply_strings("123", "456"))


# def multiply_strings(num1: str, num2: str) -> str:
#     """
#     Table multiplying
#     123
#     456
#     result = [0, 0, 0, 0, 0, 0]
#     :param num1: str
#     :param num2: str
#     :return: str (num1 * num2)
#     """
#     if num1[0] == "0" or num2[0] == "0":
#         return "0"
#
#     result = [0] * (len(num1) + len(num2))
#
#     for i in range(len(num1) -1, -1, -1):
#         for j in range(len(num2) -1, -1, -1):
#             d1 = ord(num1[i]) - ord("0")
#             d2 = ord(num2[j]) - ord("0")
#
#             total = d1 * d2 + result[i + j + 1]
#             result[i + j + 1] = total % 10
#             result[i + j] += total // 10
#
#     start = 1 if result[0] == 0 else 0
#     return "".join(chr(digit + ord("0")) for digit in result[start:])
#
# print(multiply_strings("9133", "0"))

# def add_strings(num1: str, num2: str) -> str:
#     i = len(num1) - 1
#     j = len(num2) - 1
#     carry = 0
#     result = ""
#
#     while i >= 0 or j >= 0 or carry > 0:
#         d1 = ord(num1[i]) - ord("0") if i >= 0 else 0
#         d2 = ord(num2[j]) - ord("0") if j >= 0 else 0
#
#         total = d1 + d2 + carry
#         carry = total // 10
#         result = chr(total % 10 + ord("0")) + result
#
#         i -= 1
#         j -= 1
#
#     return result
#
# print(add_strings("123", "77"))


# def longest_palindromic_substring(s: str) -> str:
#     def expand(l: int, r: int) -> tuple[int, int]:
#         best_l, best_r = 0, 0
#         while l >= 0 and r < len(s) and s[l] == s[r]:
#             if r - l > best_r - best_l:
#                 best_r = r
#                 best_l = l
#             l -= 1
#             r += 1
#         return l, r
#
#     for i in range(len(s)):
#         even_best_l, even_best_r = expand(i, i)
#         odd_best_l, odd_best_r = expand(i, i + 1)
#
#     if even_best_r - even_best_l + 1 > odd_best_r - odd_best_l + 1:
#         return s[even_best_l + 1:even_best_r - 1]
#     else:
#         return s[odd_best_l + 1:odd_best_r - 1]
#
# print(longest_palindromic_substring("abradadarba"))


# def longest_palindromic_substring(s: str) -> str:
#     n: int = len(s)
#     if n < 2:
#         return s
#
#     best_l: int = 0
#     best_r: int = 0
#
#     def expand(l: int, r: int) -> tuple[int, int]:
#         while l >= 0 and r < n and s[l] == s[r]:
#             l -= 1
#             r += 1
#         # Цикл остановился, когда s[l] != s[r] или вышли за границы.
#         # Значит, валидный палиндром остался на шаг внутри: [l + 1, r - 1].
#         return l + 1, r - 1
#
#     for i in range(n):
#         # 1. Проверяем нечётный центр (i, i)
#         l1, r1 = expand(i, i)
#         if r1 - l1 > best_r - best_l:
#             best_l, best_r = l1, r1
#
#         # 2. Проверяем чётный центр (i, i + 1)
#         l2, r2 = expand(i, i + 1)
#         if r2 - l2 > best_r - best_l:
#             best_l, best_r = l2, r2
#
#     # +1, так как правая граница среза в Python не включается
#     return s[best_l : best_r + 1]


# def longest_palindromic_substring(s: str) -> str:
#     n: int = len(s)
#     if n < 2:
#         return s
#
#     best_l: int = 0
#     best_r: int = 0
#
#     def expand(l: int, r: int) -> tuple[int, int]:
#         while l >= 0 and r < n and s[l] == s[r]:
#             l -= 1
#             r += 1
#         return l + 1, r - 1
#
#     for i in range(n):
#         l1, r1 = expand(i, i)
#         if r1 - l1 > best_r - best_l:
#             best_l, best_r = l1, r1
#
#         l2, r2 = expand(i, i + 1)
#         if r2 - l2 > best_r - best_l:
#             best_l, best_r = l2, r2
#
#     return s[best_l:best_r + 1]
#
# print(longest_palindromic_substring("badab"))


# def my_atoi(s: str) -> int:
#     digits: list[str] = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
#     result: int = 0
#     i: int = 0
#     n: int = len(s)
#
#     while s[i].startswith(" ") or s[i].startswith("_"):
#         i += 1
#
#     if s[i] == "+":
#         i += 1
#         while s[i] in digits:
#             if i < n - 1:
#                 result = (result * 10) + (ord(s[i]) - ord("0"))
#                 i += 1
#             else:
#                 break
#
#     elif s[i] == "-":
#         i += 1
#         while i < n and s[i] in digits:
#             result = (result * 10) + -(ord(s[i]) - ord("0"))
#             i += 1
#
#     elif s[i] in digits:
#         while i < n and s[i] in digits:
#             result = (result * 10) + (ord(s[i]) - ord("0"))
#             i += 1
#
#     else:
#         i += 1
#
#     return result
#
# print(my_atoi("-91283472332"))


# def string_to_integer(s: str) -> int:
#     INT_MAX: int = 2**31-1
#     INT_MIN: int = -2**31
#     n: int = len(s)
#     operations: list[str] = ["+", "-"]
#     result: int = 0
#     i: int = 0
#
#     while i < n and s[i] == " ":
#         i += 1
#
#     sign: int = 1
#     if i < n and s[i] in operations:
#         if s[i] == "-":
#             sign = -1
#         i += 1
#
#     while i < n and "0" <= s[i] <= "9":
#         digit: int = ord(s[i]) - ord("0")
#         if result > INT_MAX // 10 or (result == INT_MAX // 10 and digit > 7):
#             return INT_MAX if sign == 1 else INT_MIN
#         result = result * 10 + digit
#         i += 1
#
#     return sign * result
#
# print(string_to_integer("-042"))


# def day_1_dusty_shed(nums: list[int]) -> str:
#     seen = {}
#     for num in nums:
#         if num not in seen:
#             seen[num] = 0
#         seen[num] += 1
#
#     def three_most_often(d: dict[int, int]) -> tuple[int, dict[int, int]]:
#         max_of_three = {}
#         output = 1
#         for i in range(3):
#             key, value = max(d.items(), key=lambda item: item[1])
#             max_of_three[key] = value
#             output *= key
#             d.pop(key)
#         return output, max_of_three
#
#     print(f"Length of nums array: {len(nums)}")
#     print(f"Length of seen before three most often value: {len(seen)}")
#     print("Calculating three most often value")
#     result, often_numbers = three_most_often(seen)
#     print(f"Length of seen after three most often value: {len(seen)}")
#     return f"\nSeen: {seen}\nResult: {result}\nOften numbers: {often_numbers}"
#
# arr = [404,369,631,928,766,160,488,792,537,425,610,315,169,907,959,125,429,713,737,842,595,863,862,336,142,735,947,855,711,730,833,182,432,452,295,555,199,247,301,593,116,240,843,900,473,658,863,151,969,165,545,978,429,836,837,129,732,497,814,297,260,205,220,129,385,641,440,426,392,476,880,353,566,673,353,301,328,105,252,250,323,867,855,260,318,650,489,537,393,526,734,213,164,240,969,152,863,799,938,232,883,677,828,112,907,800,575,194,818,823,165,649,104,172,258,196,804,425,883,154,969,426,824,143,833,893,134,290,435,130,415,456,424,751,260,444,237,501,499,151,852,695,520,481,292,827,385,867,777,378,257,776,967,568,180,730,586,789,733,124,751,709,196,812,973,561,680,926,213,566,326,688,398,411,429,800,956,621,105,782,356,950,794,205,575,783,779,147,473,693,252,240,573,613,494,557,737,883,783,575,836,985,306,983,289,150,629,597,712,775,328,150,553,296,920,417,888,540,569,177,825,903,850,267,341,412,339,963,189,340,698,733,127,367,819,969,523,297,703,770,336,828,360,978,785,247,761,267,984,804,142,417,746,747,614,201,954,432,736,373,540,833,306,952,494,778,320,630,412,292,794,228,819,138,233,608,518,631,532,366,986,790,629,899,695,731,902,688,134,789,933,413,436,309,747,331,757,754,349,356,499,677,180,424,960,487,223,353,847,907,333,428,616,611,438,419,178,464,741,817,950,757,103,326,352,557,140,419,817,430,118,412,737,639,684,809,867,604,600,152,925,130,532,366,818,472,805,500,424,325,622,757,735,536,280,898,261,213,536,964,199,129,863,973,967,331,182,228,903,444,360,709,613,685,783,382,189,854,788,304,779,585,633,931,251,562,793,312,991,492,894,106,425,376,436,248,777,428,295,415,501,483,664,117,981,242,818,828,779,373,921,638,971,540,630,231,495,404,678,967,600,132,311,313,438,388,105,847,389,805,254,859,389,216,329,773,296,247,181,507,582,610,103,891,652,862,244,376,992,121,585,318,762,910,583,154,154,491,961,170,241,658,204,925,297,821,403,486,480,187,452,538,519,280,678,866,111,403,426,923,480,633,532,178,900,683,980,216,644,404,431,902,295,235,596,158,730,118,838,320,360,702,194,721,138,780,761,946,954,837,809,326,320,254,517,630,593,773,395,490,818,125,399,693,297,826,601,309,777,984,518,177,661,213,115,312,651,622,764,102,893,172,796,129,838,963,205,622,150,158,339,766,180,827,497,448,341,569,296,467,125,282,877,517,898,501,313,946,732,439,879,306,240,946,399,723,283,353,463,554,795,148,179,954,919,191,323,504,609,375,127,232,251,486,545,751,429,466,882,659,879,562,438,428,177,194,992,854,952,925,856,911,793,252,651,883,928,830,847,780,277,470,762,829,702,316,552,683,296,467,911,169,504,723,856,316,699,712,180,553,906,973,843,235,992,304,870,742,194,585,771,179,740,519,727,391,519,830,894,891,456,788,323,157,391,346,687,642,558,187,112,105,626,109,742,825,501,899,474,928,966,307,844,651,195,333,721,888,601,992,796,930,780,527,635,256,468,879,455,796,829,130,216,476,980,650,623,155,109,352,495,150,594,398,465,369,514,132,565,229,565,706,712,516,687,984,267,482,723,815,325,121,595,982,555,680,582,370,879,336,837,709,960,382,158,272,468,412,135,931,692,297,201,959,721,731,467,157,661,603,414,181,243,693,859,307,809,191,938,404,250,370,679,248,641,847,538,425,289,701,447,354,592,684,828,201,678,727,695,283,143,853,747,586,596,452,220,766,986,902,823,971,877,481,181,713,741,385,148,399,764,614,956,309,534,906,608,495,774,109,985,983,520,888,554,143,644,520,223,382,564,395,130,363,706,267,283,600,229,850,372,930,986,329,320,582,964,779,524,409,982,676,636,773,805,199,614,933,250,796,261,514,621,336,430,278,260,455,248,650,842,685,220,940,393,536,180,360,398,856,136,981,919,240,106,349,573,376,237,626,439,673,956,737,296,403,510,676,754,800,435,437,815,244,284,243,169,260,326,220,486,611,174,564,487,223,354,390,277,524,688,333,164,192,623,623,734,594,525,235,596,604,346,964,815,437,862,258,585,695,773,409,248,866,569,597,417,473,818,604,282,545,713,902,943,509,447,812,676,384,214,372,767,644,510,271,444,428,516,711,491,644,432,473,786,857,562,903,234,106,483,844,393,910,136,925,680,140,280,829,702,121,360,824,855,947,823,398,487,242,367,191,677,882,771,111,603,718,282,985,482,366,642,132,315,622,703,972,641,399,638,792,761,923,230,489,435,800,508,495,340,938,372,393,204,541,853,926,849,754,490,341,516,315,919,982,703,673,328,509,496,699,622,170,774,205,931,790,507,933,899,805,740,770,596,135,474,894,526,771,819,502,367,911,295,852,323,851,115,187,112,174,316,228,356,235,339,494,195,244,104,757,806,354,413,388,894,257,761,341,950,793,698,346,312,523,488,313,626,827,413,854,736,160,331,384,250,127,489,618,373,350,447,215,165,853,242,566,609,179,413,609,329,786,284,155,933,523,727,496,525,526,799,241,930,233,380,117,194,482,339,257,375,440,870,593,727,899,639,585,555,966,366,855,291,790,204,117,389,778,492,448,105,307,785,826,931,814,509,312,664,464,692,575,532,943,631,855,565,943,957,785,313,241,817,746,134,412,476,500,436,367,862,629,633,706,684,151,891,369,783,352,985,185,558,828,919,966,439,814,983,470,776,721,189,906,165,545,991,767,490,392,268,390,573,788,476,752,456,366,398,483,676,870,104,919,600,350,968,612,102,838,687,701,301,216,526,920,910,659,227,251,854,856,586,592,678,982,859,331,790,558,138,514,372,142,764,894,254,804,947,136,115,226,363,109,148,571,626,633,877,371,837,639,825,291,866,414,850,502,746,230,346,538,971,483,213,378,644,836,957,431,568,204,328,626,583,494,474,723,795,480,227,940,703,488,554,821,525,264,102,185,404,267,964,502,474,658,491,774,395,143,968,403,877,777,414,947,880,192,517,711,465,228,980,733,504,851,966,733,608,264,843,340,278,981,244,826,438,527,906,654,376,291,182,956,534,591,445,727,472,981,742,354,872,888,773,527,636,638,147,824,564,229,740,553,611,952,229,926,202,911,852,698,501,747,596,597,783,220,138,169,777,819,957,591,877,527,384,684,189,571,954,391,135,524,826,635,963,786,812,519,234,488,290,388,923,815,583,112,610,991,164,440,247,770,307,782,445,463,333,830,762,849,940,555,380,108,103,778,237,934,378,311,174,568,483,124,600,380,371,104,304,388,898,490,350,492,786,806,782,363,444,545,712,630,437,623,464,463,435,854,863,850,654,872,635,275,746,243,982,553,177,685,920,508,256,661,516,251,292,132,261,438,679,536,301,352,594,231,799,775,325,199,659,516,108,552,595,233,284,352,612,494,799,465,215,814,770,118,921,960,775,280,508,609,514,558,340,770,311,363,734,683,766,536,957,593,364,654,264,721,225,601,411,289,225,569,776,282,612,524,921,636,537,649,677,392,426,318,795,346,754,713,104,195,275,134,413,108,432,295,497,702,792,792,683,466,603,158,140,652,746,959,661,151,185,946,844,635,459,241,928,136,264,762,376,978,664,554,280,568,907,851,853,943,370,826,969,604,806,178,414,698,103,229,268,179,225,561,571,610,125,705,409,520,618,390,118,925,459,364,272,793,116,431,774,331,465,673,934,170,487,984,439,275,354,148,127,309,771,185,552,247,228,661,601,455,907,350,158,847,403,872,538,306,618,735,527,172,819,147,882,752,304,393,883,779,364,254,117,174,872,555,554,148,525,160,564,706,701,573,157,226,124,318,972,836,264,806,712,307,633,961,125,872,561,566,659,205,971,316,142,447,178,459,369,312,177,928,540,481,650,500,849,187,414,741,481,814,934,649,961,465,926,692,425,231,349,225,150,776,258,510,742,499,591,713,771,507,788,673,251,202,804,389,534,504,227,616,272,326,124,971,278,762,108,737,155,609,618,252,597,378,718,430,910,202,111,571,499,271,706,635,373,966,829,613,973,502,836,789,591,468,866,799,893,978,109,767,232,532,891,616,718,806,187,636,214,683,735,467,978,136,230,290,847,472,956,766,592,154,504,152,112,789,378,902,419,699,968,364,809,142,415,893,371,132,825,170,278,752,983,785,699,250,432,375,284,215,652,838,838,230,557,261,232,214,436,906,468,254,466,320,242,497,241,301,234,742,169,732,826,127,957,160,608,399,800,630,826,639,196,775,982,794,985,611,492,972,950,389,541,702,853,313,642,199,204,898,191,129,492,103,215,227,256,455,680,900,736,496,472,192,821,311,474,470,268,440,731,151,328,849,487,111,933,452,785,842,525,490,391,571,621,277,390,882,340,751,679,880,108,899,636,480,372,541,514,447,601,448,940,227,116,417,652,651,452,786,271,792,230,821,538,226,237,623,445,336,950,613,411,934,509,278,268]
# print(day_1_dusty_shed(arr))


# def is_ascending_numbers(s: str) -> bool:
#     digits = [str(i) for i in range(10)]
#     num: int = 0
#     prev_num: int = 0
#     n: int = len(s)
#     i: int = 0
#     while i < n:
#         prev_num = num
#         num = 0
#         while i < n and s[i] not in digits:
#             i += 1
#             if i == n:
#                 return True
#         while i < n and s[i] in digits:
#             num = (num * 10) +  (ord(s[i]) - ord("0"))
#             i += 1
#         if prev_num >= num:
#             return False
#     return True
#
# print(is_ascending_numbers(s = "1 box 5 x 5 "))
# print(f"Is the 0 less than 4?\nAnswer is {'0' < '4'}")


# def reversed_degree(s: str) -> int:
#     alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u",
#                 "v", "w", "x", "y", "z"]
#
#     num = 26
#     new_alphabet = {}
#     for char in alphabet:
#         new_alphabet[char] = num
#         num -= 1
#
#     result = 0
#     j = 1
#     for i in range(len(s)):
#         result = result + (new_alphabet[s[i]] * j)
#         j += 1
#     return result
#
# print(reversed_degree("abc"))