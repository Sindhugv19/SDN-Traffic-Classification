from pox.core import core
import pox.openflow.libopenflow_01 as of

from pox.lib.packet import ethernet, tcp, udp, icmp
from pox.lib.packet.ipv4 import ipv4

log = core.getLogger()

# Statistics dictionary
stats = {"TCP": 0, "UDP": 0, "ICMP": 0}


def _handle_PacketIn(event):
    try:
        packet = event.parsed

        if not packet:
            return

        ip = packet.find(ipv4)

        if ip:
           
            if isinstance(ip.payload, tcp):
                stats["TCP"] += 1
                log.info("TCP Packet detected")

          
            elif isinstance(ip.payload, udp):
                stats["UDP"] += 1
                log.info("UDP Packet detected - BLOCKED ")
                return  

           
            elif isinstance(ip.payload, icmp):
                stats["ICMP"] += 1
                log.info("ICMP Packet detected")

            
            log.info("Stats: %s", stats)

      
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg)

    except Exception:
        log.error("Packet parsing error, ignored")


def launch():
    core.openflow.addListenerByName("PacketIn", _handle_PacketIn)
    log.info("Traffic Classifier Started")