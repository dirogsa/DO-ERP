import passlib
import passlib.handlers.bcrypt as pb
print('passlib', passlib.__version__)
print('bcrypt handler source file:', getattr(pb, '__file__', None))
with open(getattr(pb, '__file__')) as f:
    lines = f.read().splitlines()
print('snippet:', '\n'.join(lines[600:630]))
