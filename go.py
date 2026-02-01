from PyQt5 import QtGui,QtCore
# from PyQt5 import QtWidgets,QtCore ==> Replace QtGui with QtWidgets

import sys
import ui_main
import numpy as np
import pyqtgraph
import SWHear


class ExampleApp(QtGui.QMainWindow, ui_main.Ui_MainWindow):
    def __init__(self, parent=None):
        pyqtgraph.setConfigOption('background', 'w') #before loading widget
        super(ExampleApp, self).__init__(parent)
        self.setupUi(self)
        self.grFFT.plotItem.showGrid(True, True)
        self.grPCM.plotItem.showGrid(True, True)
        self.maxFFT=0
        self.maxPCM=0
        self.ear = SWHear.SWHear(rate=44100,updatesPerSecond=20)
        self.ear.stream_start()

        self.freqz2label = [[np.array([697,1209]),self.label_n_1],
                            [np.array([697,1336]),self.label_n_2],
                            [np.array([697,1477]),self.label_n_3],
                            [np.array([770,1209]),self.label_n_4],
                            [np.array([770,1336]),self.label_n_5],
                            [np.array([770,1477]),self.label_n_6],
                            [np.array([852,1209]),self.label_n_7],
                            [np.array([852,1336]),self.label_n_8],
                            [np.array([852,1477]),self.label_n_9],
                            [np.array([941,1336]),self.label_n_0],]


    def setColorsOfLabels(self, plusminus):
        if np.size(self.peak_frequencies) == 2:
            for k in range(10):
                if self.compareFrequencies (self.peak_frequencies, self.freqz2label[k][0], plusminus):
                    self.freqz2label[k][1].setStyleSheet("background-color: lightgreen")
                else:
                    self.freqz2label[k][1].setStyleSheet("background-color: window")
        else:
            for k in range(10):
                self.freqz2label[k][1].setStyleSheet("background-color: window")

    #=============================================================================
    def compareFrequencies (self, frequencytuple, comparisonfrequecies, plusminus):
        # Prüfe direkte Zuordnung: freq[0] == comp[0] und freq[1] == comp[1]
        direct_match = (np.abs(frequencytuple[0] - comparisonfrequecies[0]) <= plusminus and
                        np.abs(frequencytuple[1] - comparisonfrequecies[1]) <= plusminus)

        # Prüfe gekreuzte Zuordnung: freq[0] == comp[1] und freq[1] == comp[0]
        crossed_match = (np.abs(frequencytuple[0] - comparisonfrequecies[1]) <= plusminus and
                         np.abs(frequencytuple[1] - comparisonfrequecies[0]) <= plusminus)

        return direct_match or crossed_match

    def getPeakIdxs(self, data, threshold):
        """
        Findet lokale Maxima (Peaks) in einem 1D-Array.

        Args:
            data: 1D numpy Array mit den Datenpunkten
            threshold: Schwellenwert - Peaks unter diesem Wert werden ignoriert

        Returns:
            np.ndarray: Array mit den Indizes der gefundenen Peaks
        """
        if len(data) < 3:
            return np.array([])

        peak_indices = []
        for i in range(1, len(data) - 1):
            if data[i] > data[i - 1] and data[i] > data[i + 1]:
                if data[i] >= threshold:
                    peak_indices.append(i)

        return np.array(peak_indices)
    #=============================================================================

    def update(self):
        if not self.ear.data is None and not self.ear.fft is None:
            pcmMax=np.max(np.abs(self.ear.data))
            if pcmMax>self.maxPCM:
                self.maxPCM=pcmMax
                self.grPCM.plotItem.setRange(yRange=[-pcmMax,pcmMax])
            if np.max(self.ear.fft)>self.maxFFT:
                self.maxFFT=np.max(np.abs(self.ear.fft))
                #self.grFFT.plotItem.setRange(yRange=[0,self.maxFFT])
                self.grFFT.plotItem.setRange(yRange=[0,1])
            if self.maxPCM > 0:
                level_value = int(1000.0 * float(pcmMax) / float(self.maxPCM))
                self.pbLevel.setValue(level_value)

            pen=pyqtgraph.mkPen(color='b')
            self.grPCM.plot(self.ear.datax,self.ear.data,pen=pen,clear=True)
            pen=pyqtgraph.mkPen(color='r')
            self.grFFT.plot(self.ear.fftx,self.ear.fft/self.maxFFT,pen=pen,clear=True)


            #=============================================================================
            #Complete and uncomment the following 2 lines when ready:)
            self.peak_idx_array   = self.getPeakIdxs(self.ear.fft, threshold=0.25 * self.maxFFT) #np.array([])  #Hint: use getPeakIdxs here, threshold should be a chosen fraction of maxFFT
            self.peak_frequencies = np.array([])  #Hint: freqz values are in fftx
            for i in self.peak_idx_array:
                freq = self.ear.fftx[i]
                self.peak_frequencies = np.append(self.peak_frequencies, freq)

            #print(self.peak_frequencies)   #examine the peak_frequencies and compare to the exact values in freqz2label
                                            #accordingly set the "plusminus" parameter in call to setColorsOfLabels()

            self.setColorsOfLabels(35.0)     #set the value of the tolerance band (=plusminus) here
           #=============================================================================

        QtCore.QTimer.singleShot(1, self.update) # QUICKLY repeat


    def stopping(self):
        self.ear.stream.close()


if __name__=="__main__":
    app = QtGui.QApplication(sys.argv)
    form = ExampleApp()
    form.show()

    form.update() #start with something

    app.exec_()
    form.stopping()
