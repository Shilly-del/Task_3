from selenium.webdriver.common.by import By

def create_order_locator(number):
    locator = By.XPATH, f"//*[contains(text(), '{number}')]"
    return locator

def execute_drag_and_drop(driver, source, target):
    """Выполняет drag-and-drop через JavaScript"""
    
    script = """
    function dragAndDrop(source, target) {
        const event = document.createEvent('CustomEvent');
        event.initCustomEvent('dragstart', true, true, null);
        
        event.dataTransfer = {
            data: {},
            setData: function(key, value) {
                this.data[key] = value;
            },
            getData: function(key) {
                return this.data[key];
            }
        };
        
        source.dispatchEvent(event);
        target.dispatchEvent(new CustomEvent('drop', {bubbles: true}));
        source.dispatchEvent(new CustomEvent('dragend', {bubbles: true}));
    }
    dragAndDrop(arguments[0], arguments[1]);
    """
    
    driver.execute_script(script, source, target)