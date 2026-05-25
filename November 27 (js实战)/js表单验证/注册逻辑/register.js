function form_submit() {
    var username = document.getElementById('username').value;
    var email = document.getElementById('email').value;
    var password1 = document.getElementById('password1').value;
    var password2 = document.getElementById('password2').value;
    var result = false;
    if(!username) {
        alert('名字不能为空');
        return;
    }
    if(email) {
        var emailRegex = /.+@.+.com/;
        if(!emailRegex.test(email)) {
            alert('邮箱格式不正确');
            return;
        }
    }
    else {
        alert('邮箱不能为空');
        return;
    }
    if(!password1) {
        alert('请输入密码');
        return;
    }
    if(!password2) {
        alert('请再次输入密码');
        return;
    }
    if(password1 !== password2) {
        alert('两次输入密码不一致');
        return;
    }
    var pwdRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[~!@#%^&*_\-+=]).+$/;
    if(!pwdRegex.test(password1)) {
        alert('密码应该至少包含1个大写字母、1个小写字母、1个数字和特殊字符（~!@#%^&*_-+=）');
        return;
    }
    result = true;
    if(result) {
        alert('注册成功');
        alert(username + email + password1);
    }
}