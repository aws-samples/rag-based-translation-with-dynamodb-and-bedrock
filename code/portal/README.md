## 构建Ec2所在的Role
1. principle : ec2.amazon.com
2. permission : 参考ec2_policy.json (需要修改一些变量)

## 打开Ec2 所在的security group
1. 打开80端口


## 设置环境变量
```
cp .env.example .env
# 修改.env
# 1. SECRET_KEY 必须设置为随机值，例如: openssl rand -hex 32
# 2. 至少配置一个用户，并为每个用户设置唯一的强密码
# 修改对应的docker-compose.yml
```
SECRET_KEY 未设置/过短，或没有配置用户时，后端会拒绝启动。

参数配置页面只能读取和修改名称以 `translate_` 开头的 Parameter Store 参数。

## 启动docker (直接使用docker.io中的image)
```
sudo docker compose up -d
```

## 重新构建docker images(optional)
```
# 构建然后推送 (需要更新脚本中的VERSION变量)
./build_and_push.sh --push

# 直接推送
docker push liyuan123/portal-backend:{VERSION}
docker push liyuan123/portal-frontend:{VERSION}
```

## 本地运行前端和后端服务器(optional)
```
cd backend & pip install -r requirements.txt
./start_servers.sh
```

## 登陆须知
用户在 .env 中配置，格式: USER_<name>="username,email,role,password"，角色可以是 user, admin, super-admin