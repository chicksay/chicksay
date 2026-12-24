```
$ chicksay "hi, I'm Eric. I work on AI and policy."
 ________________________________________
< hi, I'm Eric. I work on AI and policy. >
 ----------------------------------------
    \
     \   ,
       >(o)
        (_))
         ^^
```

# chicksay

Like [cowsay](https://en.wikipedia.org/wiki/Cowsay), but it's a chick.

```
$ chicksay "Im a chick!"
 _____________
< Im a chick! >
 -------------
    \
     \   ,
       >(o)
        (_))
         ^^
```

## Install

```
pip install git+https://github.com/chicksay/chicksay
```

Needs Python 3.9 or later. No other dependencies.

## Use

```
chicksay "hello"
chicksay -m sleepy "5 more minutes"
chicksay -t "what came first?"
git log -1 --format=%s | chicksay
```

Moods: `normal`, `happy`, `sleepy`, `shocked`, `dead`, `rich`

## Test

```
python -m unittest
```
