# Maintainer: MaoYaoTang <maoyaotang@163.com>

pkgname=android-signapk-gui
pkgver=1.0
pkgrel=1
pkgdesc="简单APK&刷机包图形签名工具"
arch=('any')
license=('LGPL2.1')
url="https://github.com/maoyaotang12/android-signapk-gui.git"
depends=(
  'android-signapk'   # 你的主程序包 → 必须写！
  'python'
  'python-pyqt6'
)

source=(git+$url.git)

sha256sums=('2d0a4de4cad0fac0a5792cb960dbd8a8b6f74ee36973e4f00079d1f51ecb0e90'
            '15de41c727a98fa3f5f41c492da1f1e57b1c6647d5c0676815e3e04c7e574b7b'
            'f9a254be6a618693653385593461ce1acee8a878d34a88bafbe7865dc8a0f2e5')

package() {
  # 安装 GUI 主程序
  install -Dm755 "${srcdir}/${pkgname}/signapk-gui.py" "${pkgdir}/usr/bin/signapk-gui"

  # 安装桌面图标与菜单
  install -Dm644 "${srcdir}/${pkgname}/signapk-gui.desktop" "${pkgdir}/usr/share/applications/signapk-gui.desktop"
  install -d "${pkgdir}/usr/share/icons/hicolor/scalable/apps"
  install -m644 "${srcdir}/signapk.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/signapk.svg"

  # 许可证
  install -Dm644 "${srcdir}/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
