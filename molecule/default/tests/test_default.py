import os

import testinfra.utils.ansible_runner

testinfra_hosts = testinfra.utils.ansible_runner.AnsibleRunner(
    os.environ['MOLECULE_INVENTORY_FILE']).get_hosts('all')


def test_hosts_file(host):
    f = host.file('/etc/hosts')

    assert f.exists
    assert f.user == 'root'
    assert f.group == 'root'


def test_x11vnc_package(host):
    x11vnc = host.package('x11vnc')

    assert x11vnc.is_installed


def test_rfbauth_password_file(host):
    f = host.file('/etc/x11vnc.pass')

    assert f.exists
    assert f.mode == 0o600
