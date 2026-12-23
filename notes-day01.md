# Day 1 interview answers — say each aloud first, then 2–3 sentences

1. **list vs tuple vs set — when each?**
   > Set is un ordered and cannot have duplicates,mutable
   List is ordered and can have duplicates , mutable
   Tuples are immutable and can have duplicates and also 
   
   Lists can be used when the order matters and the data needs to be changed
   Tuples where data cannot change
   Set where data can be changed but order and duplicate does not matter

2. **Mutable vs immutable — name 3 of each. Why does it matter for dict keys?**
   > Mutable objects can be changed after creation (e.g., list, dict, set), while immutable objects cannot (e.g., int, str, tuple).
   Python dictionaries are implemented as hash tables. When we insert a key-value pair (my_dict[key] = value), Python runs hash(key) to compute a memory slot (bucket) where that entry is stored.
1. Hash Stability: If a mutable object like a list were allowed as a key and we modified it later (e.g., key.append(4)), its contents—and therefore its hash—would change.
2. Lost Lookups: When we later try to look up my_dict[key], Python would calculate the new hash, look in the wrong memory slot, and fail to find the value even though the key is in the dictionary.
3. The TypeError Guardrail: Because mutable built-in types do not have a fixed hash, Python marks them as unhashable and raises TypeError: unhashable type if you try to use them as dictionary keys or set elements.

3. **How does a dict work under the hood (hashing, average O(1))?**
   >Under the hood, a dictionary allocates a contiguous block of memory (an array of slots/buckets). When you execute d[key] = value:
1. Hash the Key: Python runs hash(key) to generate a fixed-size integer.
2. Compute the Slot Index: Python masks that integer against the current array size (specifically index = hash(key) & (table_size - 1), since table sizes are always powers of 2).
3. Store the Entry: Python places the (hash, key, value) entry into that calculated slot.
Because calculating a hash and jumping directly to a memory index takes a fixed number of CPU instructions regardless of whether the dictionary has 10 items or 10 million items, lookups take O(1) average time.


4. **`==` vs `is`**
   > == this compares the value 
   is compares the memory address

5. **Shallow vs deep copy — give a bug shallow copy causes.**
   > A shallow copy duplicates only the outer container while keeping references to the same inner nested objects, whereas a deep copy recursively duplicates both the outer container and every nested object inside it.
   Shallow copy can overwrite the original value,When copying a nested structure (like a 2D matrix, adjacency list, or list of dictionaries), mutating an inner element in the copy silently corrupts the original:

**One sentence: the thing I can now explain that I couldn't yesterday.**
> This excerside has refreshed my python knowledge ,

## Tonight (Tue Dec 22) — Day 1 close-out only

Updated after Shivani finished all 20 functions, committed, and pushed on
Dec 22 afternoon, then stepped away for food preparation and said she can
only resume at night. She committed to completing the Day 1 deliverables
tonight, before tomorrow. Day 2 starts tomorrow (Wed Dec 23) — it is not
stacked onto tonight.

When you sit down tonight, send Luna "starting", then:

- **First 45 min** — 3 timed problems, 15 min each (`day01_timed_problems.py`),
  complexity written under each
- **Next 25 min** — these 5 answers, aloud then written
- **Then** — commit + push both files, and send Luna the evidence:
  self-checks passing (x/8), notes done or not, push confirmed

That's Day 1 fully closed. Nothing else for the night folks.
