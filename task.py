
plugin_registry = {}

class PluginMeta(type):
    def __new__(cls, name, bases, attrs):
        new_class = super().__new__(cls, name, bases, attrs)
        plugin_registry[name] = new_class
        return new_class


class PluginA(metaclass=PluginMeta):
    def execute(self):
        return "PluginA выполнен"


class PluginB(metaclass=PluginMeta):
    def execute(self):
        return "PluginB выполнен"

if __name__ == "__main__":
    print("Зарегистрированные классы:")
    for name in plugin_registry:
        print(f"  - {name}")
    
    print("\nПример использования:")
    plugin_a = plugin_registry['PluginA']()
    print(f"PluginA: {plugin_a.execute()}")
    
            
