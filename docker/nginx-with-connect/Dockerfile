FROM alpine:latest

ARG NGINX_VERSION=1.27.1
ARG NGINX_DOWNLOAD_URL=http://nginx.org/download/nginx-${NGINX_VERSION}.tar.gz
ARG NGINX_PATH=/usr/local/nginx
ARG MODULE_DOWNLOAD_URL=https://github.com/chobits/ngx_http_proxy_connect_module.git
ARG MODULE_PATCH_NAME=proxy_connect_rewrite_102101.patch

ENV PATH="$PATH:${NGINX_PATH}"

WORKDIR /nginx-build

RUN apk add --update --no-cache \
    patch \
    gcc \
    build-base \
    make \
    pcre-dev \
    zlib-dev

ADD ${NGINX_DOWNLOAD_URL} .
ADD ${MODULE_DOWNLOAD_URL} ./ngx_http_proxy_connect_module

RUN tar -xzvf nginx-${NGINX_VERSION}.tar.gz && \
    rm -rf nginx-${NGINX_VERSION}.tar.gz

WORKDIR /nginx-build/nginx-${NGINX_VERSION}

RUN patch -p1 < ../ngx_http_proxy_connect_module/patch/${MODULE_PATCH_NAME}

RUN ./configure \
        --sbin-path=${NGINX_PATH}/nginx \
        --conf-path=${NGINX_PATH}/nginx.conf \
        --pid-path=${NGINX_PATH}/nginx.pid \
        --add-module=../ngx_http_proxy_connect_module \
    && make \
    && make install

RUN ln -sf /dev/stdout ${NGINX_PATH}/logs/access.log \
    && ln -sf /dev/stderr ${NGINX_PATH}/logs/error.log

# WORKDIR /docker-entrypoint.d

# COPY docker-entrypoint.sh .
# COPY 10-listen-on-ipv6-by-default.sh .
# COPY 15-local-resolvers.envsh .
# COPY 20-envsubst-on-templates.sh .
# COPY 30-tune-worker-processes.sh .
# ENTRYPOINT ["./docker-entrypoint.sh"]

EXPOSE 80

STOPSIGNAL SIGQUIT

CMD ["nginx", "-g", "daemon off;"]

