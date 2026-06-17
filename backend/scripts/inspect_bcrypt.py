import bcrypt, sys
print('bcrypt module:', bcrypt)
print('__file__:', getattr(bcrypt, '__file__', None))
print('__about__ exists:', hasattr(bcrypt, '__about__'))
print('attrs sample:', [n for n in dir(bcrypt) if not n.startswith('__')][:80])
try:
    print('bcrypt.__version__:', getattr(bcrypt, '__version__', None))
except Exception as e:
    print('error reading __version__:', e)

# show package location
import inspect
print('inspect.getsourcefile(bcrypt):', inspect.getsourcefile(bcrypt))
print('sys.path:', sys.path[:5])
