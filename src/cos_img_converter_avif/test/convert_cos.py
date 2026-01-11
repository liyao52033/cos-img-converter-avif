import os

from ..main import convert_cos_bucket_images_to_avif_func, rename_cos_folder_func, \
    delete_non_avif_cos_images_func, COS_BUCKET, convert_cos_images_to_avif_func

print(f"当前 COS_BUCKET: {COS_BUCKET}")
print()

if COS_BUCKET :
        try:
            print("正在执行转换...")

            # result = convert_cos_bucket_images_to_avif_func(prefix="test/", max_files=500)
            # print(f"转换结果: { result}")

            # rename = rename_cos_folder_func(old_prefix="converted/", new_prefix="avif_converted/", is_delete_old_object=False)
            # print(f"转换结果: {rename}")

            # delete = delete_non_avif_cos_images_func(bucket=COS_BUCKET, exclude_extensions=[], prefix="converted/", max_files=500, images_only=True)
            # print(f"删除结果: {delete}")


            # convert = convert_cos_images_to_avif_func([
            #     "https://img.xiaoying.org.cn/img/20251004141152145.gif",
            #     "https://img.xiaoying.org.cn/img/20251004194533736.png",
            #     "./8.jpg"
            #
            # ])
            # print(f"转换结果: {convert}")

        except Exception as e:
            print(f"执行出错: {e}")
            print("请确保:")
            print("- 腾讯云COS存储桶存在且有访问权限")
            print("- 存储桶中有可转换的图片文件")
            print("- 网络连接正常")