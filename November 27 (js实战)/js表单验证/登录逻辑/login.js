function login_form() {
    var username = document.getElementById('username');
    var password = document.getElementById('password');
    var emailRegex = /.+@.+.com/;
    if(!(username.value && password.value)) {
        var t = document.getElementById('tips');
        t.innerHTML = '<span id="tips" style="color: red">表单数据不能为空</span>';
        return false;
    }
    if(!emailRegex.test(username.value)) {
        var t = document.getElementById('tips');
        t.innerHTML = '<span id="tips" style="color: red">用户名必须是邮箱格式</span>';
        return false;
    }
    var pwdRegex = /.{6,16}/;
    if(!pwdRegex.test(password.value)) {
        var t = document.getElementById('tips');
        t.innerHTML = '<span id="tips" style="color: red">密码必须是6-16位</span>';
        return false;
    }
    alert('登录成功！');
    return true;
}