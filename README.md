# sort
排序设计 一步处理 用哈希计数（2n），拿出相同值分别放到临时集合，再留下一个相同值，记为新集合
 二步处理 新集合，拿出最大值和最小值，还有元素个数。根据最大值和最小值，元素位次构建出一次函数。遍历一次原集合，每个元素用一次函数反算出位置，然后放进去，桶内有2个及以上的元素，递归二步处理。最后临时集合替换相同值，完成排序。
Sorting Design
Step 1: Processing
Use hash counting (2n). Put identical values into a temporary set separately, retain only one copy of each duplicate value, and treat the resulting data as a new set.

Step 2: Processing
From the new set, extract the maximum value, the minimum value, and the number of elements. Construct a linear function based on the maximum value, minimum value and element indices, and compute the set of values for each x (element index). Traverse the original set once. For each element, calculate its position inversely using the linear function and place it into the corresponding bucket. If a bucket contains two or more elements, recursively perform Step 2. Finally, substitute the duplicate values from the temporary set back to finish sorting.

