# No mechanical artifacts were found in the profile (see README.md).
# The cleaned draft is a byte-for-byte copy of the raw file.
import shutil,sys
shutil.copyfile(sys.argv[1], sys.argv[2])
