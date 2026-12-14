import re
import sys

if len(sys.argv)-1 != 2:
  print("none")
else:
  matches =  re.findall(re.escape(sys.argv[1]), sys.argv[2], flags=re.IGNORECASE)
  if len(matches) == 0:
   print("none")
  else:
    print(len(matches))
