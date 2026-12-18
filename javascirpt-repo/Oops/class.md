## Class

```javascript
class Dog {
    // constructor
    constructor() {
        console.log("Dog class")
    }
}
```

### Class Method

```javascript
class Dog {
    constructor() {
        this.name = 'Dog'
    }

    // class method
    bark() {
        console.log(this.name)
        console.log('vow vow...')
    }
}
```


Note: Static properties are accessed using the class name (Dog.sound), not directly through an object.


## Access Modifiers
### Types of Access Modifiers
- Public (default)
- Private
- Protected






```javascript
class Dog {
    static sound = 'vow'

    constructor(name) {
        this.#owner
        this.name = name
    }

    bark() {
        console.log('vow vow...')
    }
}

d = new Dog('husky')
console.log(d.name)
console.log(d.#owner) // will throw error
```
