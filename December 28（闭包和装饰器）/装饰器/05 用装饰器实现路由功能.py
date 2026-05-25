class Router:
    def __init__(self):
        self.routes = {}

    def register(self, url):
        def add(func):
            self.routes[url] = func
            return func
        return add

    def handle_request(self, route):
        if route in self.routes.keys():
            self.routes[route]()
        else:
            print("404 Not Found")


router = Router()


@router.register('/')
def index():
    print('访问首页')


@router.register('/login')
def login():
    print('访问登录页面')


@router.register('/register')
def register():
    print("访问注册页面")


router.handle_request('/')
router.handle_request('/login')
router.handle_request('/register')
router.handle_request('/user')
